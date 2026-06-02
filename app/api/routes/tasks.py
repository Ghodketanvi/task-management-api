"""Task routes."""

from typing import Optional

from fastapi import APIRouter, status, Query

from app.crud.task import (
    get_task, get_user_tasks, create_task,
    update_task, delete_task, update_task_status
)
from app.dependencies import CurrentUser, DatabaseSession
from app.models.task import TaskStatus, TaskPriority
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate, TaskStatusUpdate
from app.utils.exceptions import TaskNotFound

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])


@router.get("/", response_model=list[TaskResponse])
def list_tasks(
    current_user: CurrentUser,
    db: DatabaseSession,
    status_filter: Optional[TaskStatus] = Query(None, alias="status"),
    priority: Optional[TaskPriority] = None,
    category_id: Optional[int] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    """List all tasks for the current user with optional filtering."""
    return get_user_tasks(
        db,
        current_user.id,
        status=status_filter,
        priority=priority,
        category_id=category_id,
        skip=skip,
        limit=limit,
    )


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_new_task(
    task: TaskCreate,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Create a new task."""
    return create_task(db, task, current_user.id)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task_details(
    task_id: int,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Get task details."""
    task = get_task(db, task_id, current_user.id)
    if not task:
        raise TaskNotFound()
    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task_details(
    task_id: int,
    task_update: TaskUpdate,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Update a task."""
    updated_task = update_task(db, task_id, current_user.id, task_update)
    if not updated_task:
        raise TaskNotFound()
    return updated_task


@router.patch("/{task_id}/status", response_model=TaskResponse)
def update_task_status_endpoint(
    task_id: int,
    status_update: TaskStatusUpdate,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Update task status."""
    updated_task = update_task_status(db, task_id, current_user.id, status_update.status)
    if not updated_task:
        raise TaskNotFound()
    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_endpoint(
    task_id: int,
    current_user: CurrentUser,
    db: DatabaseSession,
):
    """Delete a task."""
    success = delete_task(db, task_id, current_user.id)
    if not success:
        raise TaskNotFound()
    return None