"""Category CRUD operations."""

from sqlalchemy.orm import Session

from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate


def get_category(db: Session, category_id: int, user_id: int) -> Category | None:
    """Get a category by ID (owned by user)."""
    return db.query(Category).filter(
        Category.id == category_id,
        Category.user_id == user_id,
    ).first()


def get_user_categories(db: Session, user_id: int, skip: int = 0, limit: int = 50) -> list[Category]:
    """Get all categories for a user."""
    return db.query(Category).filter(
        Category.user_id == user_id,
    ).offset(skip).limit(limit).all()


def create_category(db: Session, category: CategoryCreate, user_id: int) -> Category:
    """Create a new category."""
    db_category = Category(**category.model_dump(), user_id=user_id)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_category(db: Session, category_id: int, user_id: int, category: CategoryUpdate) -> Category | None:
    """Update a category."""
    db_category = get_category(db, category_id, user_id)
    if not db_category:
        return None

    update_data = category.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_category, field, value)

    db.commit()
    db.refresh(db_category)
    return db_category


def delete_category(db: Session, category_id: int, user_id: int) -> bool:
    """Delete a category."""
    db_category = get_category(db, category_id, user_id)
    if not db_category:
        return False
    db.delete(db_category)
    db.commit()
    return True