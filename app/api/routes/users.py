"""User routes."""

from fastapi import APIRouter, status

from app.crud.user import get_user, update_user, delete_user
from app.dependencies import CurrentUser, DatabaseSession
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate
from app.utils.exceptions import UserNotFound

router = APIRouter(prefix="/api/v1/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
def get_current_user_profile(current_user: CurrentUser) -> User:
    """Get current user profile."""
    return current_user


@router.put("/me", response_model=UserResponse)
def update_current_user(
    user_update: UserUpdate,
    current_user: CurrentUser,
    db: DatabaseSession,
) -> User:
    """Update current user profile."""
    updated_user = update_user(db, current_user.id, user_update)
    if not updated_user:
        raise UserNotFound()
    return updated_user


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
def delete_current_user(
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Delete current user account."""
    success = delete_user(db, current_user.id)
    if not success:
        raise UserNotFound()
    return None