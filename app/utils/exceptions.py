"""Custom exceptions for the application."""

from fastapi import HTTPException, status


class UserAlreadyExists(HTTPException):
    """Exception raised when user already exists."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists",
        )


class UserNotFound(HTTPException):
    """Exception raised when user is not found."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )


class TaskNotFound(HTTPException):
    """Exception raised when task is not found."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )


class CategoryNotFound(HTTPException):
    """Exception raised when category is not found."""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )