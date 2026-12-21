from fastapi import APIRouter, HTTPException, Depends, Header
from supabase import create_client
from supabase_auth.errors import AuthApiError
from app.core.config import settings
from app.schemas.user_schema import UserAuth
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

# Check env
if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
    raise ValueError("Supabase URL or Key missing in .env!")

supabase = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)

@router.post("/register")
def register(user: UserAuth):
    try:
        resp = supabase.auth.sign_up({"email": user.email, "password": user.password})
        if resp.user is None:
            raise HTTPException(status_code=400, detail="Registration failed")
        needs_confirmation = resp.session is None
        return {
            "message": "Check your email to confirm your account" if needs_confirmation else "User registered",
            "email": user.email,
            "needs_confirmation": needs_confirmation,
        }
    except AuthApiError as e:
        raise HTTPException(status_code=400, detail=f"Supabase error: {e}")


@router.post("/login")
def login(user: UserAuth):
    try:
        resp = supabase.auth.sign_in_with_password({"email": user.email, "password": user.password})
        if resp.user is None:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return {"message": "Login successful", "token": resp.session.access_token}
    except AuthApiError as e:
        if getattr(e, "code", None) == "email_not_confirmed":
            raise HTTPException(
                status_code=403,
                detail="Please confirm your email before logging in. Check your inbox for the confirmation link.",
            )
        raise HTTPException(status_code=400, detail=f"Supabase error: {e}")



@router.get("/profile")
def get_profile(user=Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at
    }


@router.get("/me")
def get_current_user_info(user=Depends(get_current_user)):
    """Get current user info including admin status"""
    return {
        "id": user.id,
        "email": user.email,
        "is_admin": user.email in settings.ADMIN_EMAILS
    }
