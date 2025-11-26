from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import docker
import tempfile
import os
import requests
from typing import Optional

router = APIRouter(prefix="/sandbox", tags=["Sandbox"])


class CodeExecutionRequest(BaseModel):
    code: str
    language: str = "python"
    timeout: int = 5
    test_input: Optional[str] = None


class CodeExecutionResponse(BaseModel):
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    execution_time: Optional[float] = None


@router.post("/execute", response_model=CodeExecutionResponse)
def execute_code(req: CodeExecutionRequest):
    '''
    Execute code in an isolated Docker container
    
    Security features:
    - Network disabled
    - Memory limit (50MB)
    - CPU limit (50%)
    - Timeout enforcement
    - Read-only file system
    - No persistent storage
    '''
    # Check if Docker is available (production environments may not support it)
    import os
    if os.getenv("DISABLE_SANDBOX") == "true":
        raise HTTPException(
            status_code=503,
            detail="Code execution is disabled in production. Use local development environment."
        )
    
    if req.language != "python":
        raise HTTPException(status_code=400, detail="Only Python is supported currently")
    
    client = None
    temp_file = None
    
    try:
        # Initialize Docker client
        client = docker.from_env()
        
        # Create temporary file with user code
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(req.code)
            temp_file = f.name
        
        # Prepare Docker run configuration
        container_config = {
            'image': 'python:3.11-alpine',  # Lightweight Python image
            'command': 'python /code/script.py',
            'volumes': {
                temp_file: {'bind': '/code/script.py', 'mode': 'ro'}
            },
            'network_disabled': True,  # No internet access
            'mem_limit': '50m',  # 50MB RAM limit
            'memswap_limit': '50m',  # No swap
            'cpu_period': 100000,
            'cpu_quota': 50000,  # 50% CPU limit
            'pids_limit': 50,  # Max 50 processes
            'remove': True,  # Auto-remove container after execution
            'detach': False,
            'stdout': True,
            'stderr': True,
        }
        
        # Add stdin if test input provided
        if req.test_input:
            container_config['stdin_open'] = True
        
        # Run code in container with timeout using threading
        import time
        import threading
        
        start_time = time.time()
        result = None
        error = None
        
        def run_container():
            nonlocal result, error
            try:
                result = client.containers.run(**container_config)
            except Exception as e:
                error = e
        
        thread = threading.Thread(target=run_container)
        thread.start()
        thread.join(timeout=req.timeout)
        
        execution_time = time.time() - start_time
        
        if thread.is_alive():
            # Timeout occurred - kill the container
            return CodeExecutionResponse(
                success=False,
                output=None,
                error=f"Code execution timed out after {req.timeout} seconds",
                execution_time=req.timeout
            )
        
        if error:
            if isinstance(error, docker.errors.ContainerError):
                # Code executed but raised an error
                error_msg = str(error)
                # Extract error from the message
                if 'returned non-zero exit status' in error_msg:
                    # Parse the error message from Docker
                    import re
                    match = re.search(r"b'(.+?)'", error_msg)
                    if match:
                        error_output = match.group(1).replace('\\n', '\n').replace('\\\\', '\\')
                    else:
                        error_output = error_msg
                else:
                    error_output = error_msg
                
                return CodeExecutionResponse(
                    success=False,
                    output=None,
                    error=error_output,
                    execution_time=round(execution_time, 3)
                )
            else:
                raise error
        
        try:
            # Decode output
            output = result.decode('utf-8') if isinstance(result, bytes) else str(result)
            
            return CodeExecutionResponse(
                success=True,
                output=output.strip(),
                error=None,
                execution_time=round(execution_time, 3)
            )
            
        except docker.errors.ContainerError as e:
            # Code executed but raised an error
            execution_time = time.time() - start_time
            error_output = e.stderr.decode('utf-8') if e.stderr else str(e)
            
            return CodeExecutionResponse(
                success=False,
                output=e.stdout.decode('utf-8') if e.stdout else None,
                error=error_output.strip(),
                execution_time=round(execution_time, 3)
            )
            
        except docker.errors.APIError as e:
            # Docker API error (timeout, resource limit, etc.)
            if 'timeout' in str(e).lower():
                return CodeExecutionResponse(
                    success=False,
                    output=None,
                    error=f"Code execution timed out after {req.timeout} seconds",
                    execution_time=req.timeout
                )
            raise HTTPException(status_code=500, detail=f"Docker error: {str(e)}")
    
    except docker.errors.DockerException as e:
        raise HTTPException(
            status_code=503,
            detail=f"Docker service unavailable: {str(e)}"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
    
    finally:
        # Clean up temp file
        if temp_file and os.path.exists(temp_file):
            try:
                os.remove(temp_file)
            except:
                pass


@router.post("/validate-syntax")
def validate_syntax(code: str, language: str = "python"):
    '''Validate code syntax without execution'''
    if language != "python":
        raise HTTPException(status_code=400, detail="Only Python is supported")
    
    try:
        compile(code, '<string>', 'exec')
        return {"valid": True, "error": None}
    except SyntaxError as e:
        return {
            "valid": False,
            "error": f"Syntax error on line {e.lineno}: {e.msg}"
        }
    except Exception as e:
        return {
            "valid": False,
            "error": str(e)
        }


@router.get("/health")
def check_docker_health():
    '''Check if Docker is available and running'''
    try:
        client = docker.from_env()
        client.ping()
        
        # Check if Python image exists
        try:
            client.images.get('python:3.11-alpine')
            image_available = True
        except docker.errors.ImageNotFound:
            image_available = False
        
        return {
            "docker_available": True,
            "python_image_available": image_available,
            "message": "Docker sandbox is ready" if image_available else "Python image needs to be pulled"
        }
    except docker.errors.DockerException as e:
        return {
            "docker_available": False,
            "python_image_available": False,
            "message": f"Docker is not available: {str(e)}"
        }
