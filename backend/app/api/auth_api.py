import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.profile_schema import UpdatePasswordRequest, UpdateProfileRequest
from app.schemas.user_schema import UserLogin, UserRegister
from app.services.auth_service import (
    change_password,
    get_current_user_service,
    login_user,
    register_user,
    update_profile,
)
from app.utils.auth_dependency import get_current_user

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserRegister, db: Session = Depends(get_db)):
    try:
        created_user = register_user(db, user)
        return {"message": "Registration Successful", "user_id": created_user.id}
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Registration failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration could not be completed. Please try again.",
        ) from exc


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    try:
        token = login_user(db, user.email, user.password)
        return {"access_token": token, "token_type": "bearer"}
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc)) from exc


@router.get("/me")
def get_me(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    user = get_current_user_service(db, current_user["user_id"])
    return {"id": user.id, "name": user.name, "email": user.email}


@router.put("/profile")
def profile_update(
    request: UpdateProfileRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        user = update_profile(db, current_user["user_id"], request.name)
        return {"message": "Profile updated", "name": user.name}
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.put("/password")
def change_password_api(
    request: UpdatePasswordRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        change_password(
            db, current_user["user_id"], request.current_password, request.new_password
        )
        return {"message": "Password updated"}
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
