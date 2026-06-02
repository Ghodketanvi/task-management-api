# Task Management API

A modern REST API for managing tasks with user authentication, built with FastAPI and PostgreSQL.

## Features

✅ User Authentication & Authorization (JWT)
✅ CRUD Operations for Tasks
✅ Task Categories
✅ Task Filtering & Sorting
✅ Priority Levels & Due Dates
✅ Task Status Tracking
✅ API Documentation (Swagger UI)
✅ Comprehensive Error Handling
✅ Input Validation with Pydantic

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT (python-jose)
- **Password Hashing:** bcrypt
- **Testing:** pytest

## Project Structure

```
task-management-api/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration settings
│   ├── database.py             # Database connection setup
│   ├── dependencies.py         # Shared dependencies
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py             # User model
│   │   ├── task.py             # Task model
│   │   └── category.py         # Category model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py             # User schemas
│   │   ├── task.py             # Task schemas
│   │   └── category.py         # Category schemas
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py             # User CRUD operations
│   │   ├── task.py             # Task CRUD operations
│   │   └── category.py         # Category CRUD operations
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── users.py        # User endpoints
│   │       ├── tasks.py        # Task endpoints
│   │       ├── categories.py   # Category endpoints
│   │       └── auth.py         # Authentication endpoints
│   └── utils/
│       ├── __init__.py
│       ├── security.py         # JWT & password utilities
│       └── exceptions.py       # Custom exceptions
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_tasks.py
│   └── test_users.py
├── requirements.txt
├── .env.example
├── .gitignore
├── pytest.ini
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.9+
- PostgreSQL 12+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Ghodketanvi/task-management-api.git
cd task-management-api
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

5. **Create database tables**
```bash
python -c "from app.database import engine, Base; from app.models import user, task, category; Base.metadata.create_all(bind=engine)"
```

6. **Run the application**
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the application is running, visit:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get JWT token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update user profile
- `DELETE /api/v1/users/me` - Delete user account

### Tasks
- `GET /api/v1/tasks` - List all tasks (with filtering)
- `POST /api/v1/tasks` - Create a new task
- `GET /api/v1/tasks/{task_id}` - Get a specific task
- `PUT /api/v1/tasks/{task_id}` - Update a task
- `DELETE /api/v1/tasks/{task_id}` - Delete a task
- `PATCH /api/v1/tasks/{task_id}/status` - Update task status

### Categories
- `GET /api/v1/categories` - List all categories
- `POST /api/v1/categories` - Create a new category
- `GET /api/v1/categories/{category_id}` - Get a category
- `PUT /api/v1/categories/{category_id}` - Update a category
- `DELETE /api/v1/categories/{category_id}` - Delete a category

## Testing

### Run all tests
```bash
pytest
```

### Run with coverage
```bash
pytest --cov=app --cov-report=html
```

### Run specific test file
```bash
pytest tests/test_tasks.py -v
```

## Example Usage

### 1. Register a User
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123",
    "full_name": "John Doe"
  }'
```

### 2. Login
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

### 3. Create a Task
```bash
curl -X POST "http://localhost:8000/api/v1/tasks" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project",
    "description": "Finish documentation",
    "priority": "high"
  }'
```

### 4. List Tasks with Filtering
```bash
curl -X GET "http://localhost:8000/api/v1/tasks?status=pending&priority=high" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Environment Variables

Create a `.env` file:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost/task_db

# JWT
SECRET_KEY=your-super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
APP_NAME=Task Management API
APP_VERSION=1.0.0
DEBUG=False
```

## Best Practices Implemented

✅ Clean code architecture with separation of concerns
✅ Security with password hashing and JWT authentication
✅ Error handling with custom exceptions
✅ Input validation with Pydantic models
✅ Comprehensive docstrings
✅ Unit and integration tests
✅ SQLAlchemy ORM with proper relationships
✅ Pagination and filtering
✅ Environment-based configuration

## License

MIT License

---

**Built by Ghodketanvi**
