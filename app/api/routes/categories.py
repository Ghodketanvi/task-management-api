"""Category routes."""

from fastapi import APIRouter, status, Query

from app.crud.category import (
    get_category, get_user_categories, create_category,
    update_category, delete_category
)
from app.dependencies import CurrentUser, DatabaseSession
from app.schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate
from app.utils.exceptions import CategoryNotFound

router = APIRouter(prefix="/api/v1/categories", tags=["categories"])


@router.get("/", response_model=list[CategoryResponse])
def list_categories(
    current_user: CurrentUser,
    db: DatabaseSession,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    """List all categories for the current user."""
    return get_user_categories(db, current_user.id, skip, limit)


@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_new_category(
    category: CategoryCreate,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Create a new category."""
    return create_category(db, category, current_user.id)


@router.get("/{category_id}", response_model=CategoryResponse)
def get_category_details(
    category_id: int,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Get category details."""
    category = get_category(db, category_id, current_user.id)
    if not category:
        raise CategoryNotFound()
    return category


@router.put("/{category_id}", response_model=CategoryResponse)
def update_category_details(
    category_id: int,
    category_update: CategoryUpdate,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Update a category."""
    updated_category = update_category(db, category_id, current_user.id, category_update)
    if not updated_category:
        raise CategoryNotFound()
    return updated_category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category_endpoint(
    category_id: int,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Delete a category."""
    success = delete_category(db, category_id, current_user.id)
    if not success:
        raise CategoryNotFound()
    return None