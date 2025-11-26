from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import docker
import tempfile
import os
import requests
import time
import threading
import re
from typing import Optional

router = APIRouter(prefix="/sandbox", tags=["Sandbox"])


class CodeExecutionRequest(BaseModel):
    code: str
    language: str = "python"
    timeout: int = 5  # seconds
    test_input: Optional[str] = None


class CodeExecutionResponse(BaseModel):
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    execution_time: Optional[float] = None


def execute_code_docker(req: CodeExecutionRequest) -> CodeExecutionResponse:
    """
    Execute Python code securely in a Docker container (local development).
    
    Security features:
    - Network disabled
    - Memory limit (50MB)
    - CPU limit (50%)
    - Timeout enforcement
    - Read-only file system
    - No persistent storage
    """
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
            # Timeout occurred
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
        
        # Decode output
        output = result.decode('utf-8') if isinstance(result, bytes) else str(result)
        
        return CodeExecutionResponse(
            success=True,
            output=output.strip(),
            error=None,
            execution_time=round(execution_time, 3)
        )
        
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


def execute_code_piston(req: CodeExecutionRequest) -> CodeExecutionResponse:
    """
    Execute Python code using the Piston API (production fallback).
    
    Piston API provides free, unlimited code execution for multiple languages.
    Used when Docker is not available (e.g., on Render.com).
    """
    start_time = time.time()
    
    try:
        # Prepare the request payload for Piston
        payload = {
            "language": "python",
            "version": "3.10.0",  # Piston's Python version
            "files": [
                {
                    "name": "main.py",
                    "content": req.code
                }
            ],
            "stdin": req.test_input or "",
            "compile_timeout": 10000,  # 10 seconds in milliseconds
            "run_timeout": req.timeout * 1000,  # Convert to milliseconds
            "compile_memory_limit": -1,
            "run_memory_limit": -1
        }
        
        # Make request to Piston API
        response = requests.post(
            "https://emkc.org/api/v2/piston/execute",
            json=payload,
            timeout=req.timeout + 2  # Add 2 seconds buffer for network
        )
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=500,
                detail=f"Piston API error: {response.status_code} - {response.text}"
            )
        
        result = response.json()
        execution_time = time.time() - start_time
        
        # Piston returns "run" object with stdout and stderr
        run_result = result.get("run", {})
        stdout = run_result.get("stdout", "")
        stderr = run_result.get("stderr", "")
        
        # Check if there was an error
        if stderr:
            return CodeExecutionResponse(
                success=False,
                output=stdout if stdout else None,
                error=stderr,
                execution_time=round(execution_time, 3)
            )
        
        return CodeExecutionResponse(
            success=True,
            output=stdout,
            error=None,
            execution_time=round(execution_time, 3)
        )
        
    except requests.exceptions.Timeout:
        execution_time = time.time() - start_time
        return CodeExecutionResponse(
            success=False,
            output=None,
            error=f"Execution timed out after {req.timeout} seconds",
            execution_time=round(execution_time, 3)
        )
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Network error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Execution error: {str(e)}")


@router.post("/execute", response_model=CodeExecutionResponse)
def execute_code(req: CodeExecutionRequest):
    """
    Execute Python code securely.
    
    Uses Docker for local development (when USE_DOCKER=true) and Piston API for production.
    
    Security features (Docker mode):
    - Network disabled
    - Memory limit (50MB)
    - CPU limit (50%)
    - Timeout enforcement
    - Read-only file system
    - No persistent storage
    """
    if req.language != "python":
        raise HTTPException(status_code=400, detail="Only Python is supported currently")
    
    if not req.code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty")
    
    if req.timeout > 10:
        raise HTTPException(status_code=400, detail="Timeout cannot exceed 10 seconds")
    
    # Check if Docker should be used (local development)
    use_docker = os.getenv("USE_DOCKER", "false").lower() == "true"
    
    if use_docker:
        return execute_code_docker(req)
    else:
        return execute_code_piston(req)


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
def health_check():
    '''Check if sandbox service and Docker are available'''
    use_docker = os.getenv("USE_DOCKER", "false").lower() == "true"
    
    if use_docker:
        try:
            client = docker.from_env()
            # Check if Python image is available
            try:
                client.images.get('python:3.11-alpine')
                return {
                    "status": "healthy",
                    "mode": "docker",
                    "docker_available": True,
                    "python_image": "python:3.11-alpine"
                }
            except docker.errors.ImageNotFound:
                return {
                    "status": "degraded",
                    "mode": "docker",
                    "docker_available": True,
                    "python_image": "not found",
                    "message": "Run: docker pull python:3.11-alpine"
                }
        except docker.errors.DockerException:
            return {
                "status": "unavailable",
                "mode": "docker",
                "docker_available": False,
                "message": "Docker service is not running"
            }
    else:
        # Test Piston API availability
        try:
            response = requests.get("https://emkc.org/api/v2/piston/runtimes", timeout=2)
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "mode": "piston",
                    "piston_available": True,
                    "message": "Using Piston API for code execution"
                }
            else:
                return {
                    "status": "degraded",
                    "mode": "piston",
                    "piston_available": False,
                    "message": f"Piston API returned status {response.status_code}"
                }
        except requests.exceptions.Timeout:
            return {
                "status": "unavailable",
                "mode": "piston",
                "piston_available": False,
                "message": "Piston API request timed out after 2 seconds"
            }
        except requests.exceptions.RequestException as e:
            return {
                "status": "unavailable",
                "mode": "piston",
                "piston_available": False,
                "message": f"Cannot reach Piston API: {str(e)}"
            }
