"""Task CRUD operations."""

from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.task import Task, TaskStatus, TaskPriority
from app.schemas.task import TaskCreate, TaskUpdate


def get_task(db: Session, task_id: int, user_id: int) -> Optional[Task]:
    """Get a task by ID (owned by user)."""
    return db.query(Task).filter(
        and_(Task.id == task_id, Task.user_id == user_id)
    ).first()


def get_user_tasks(
    db: Session,
    user_id: int,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    category_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 50,
) -> list[Task]:
    """Get tasks for a user with optional filtering."""
    query = db.query(Task).filter(Task.user_id == user_id)

    if status:
        query = query.filter(Task.status == status)
    if priority:
        query = query.filter(Task.priority == priority)
    if category_id:
        query = query.filter(Task.category_id == category_id)

    return query.order_by(Task.created_at.desc()).offset(skip).limit(limit).all()


def create_task(db: Session, task: TaskCreate, user_id: int) -> Task:
    """Create a new task."""
    db_task = Task(**task.model_dump(), user_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def update_task(db: Session, task_id: int, user_id: int, task: TaskUpdate) -> Optional[Task]:
    """Update a task."""
    db_task = get_task(db, task_id, user_id)
    if not db_task:
        return None

    update_data = task.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)

    db.commit()
    db.refresh(db_task)
    return db_task


def update_task_status(db: Session, task_id: int, user_id: int, status: TaskStatus) -> Optional[Task]:
    """Update task status."""
    db_task = get_task(db, task_id, user_id)
    if not db_task:
        return None

    db_task.status = status
    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int, user_id: int) -> bool:
    """Delete a task."""
    db_task = get_task(db, task_id, user_id)
    if not db_task:
        return False
    db.delete(db_task)
    db.commit()
    return True