# Database Migrations with Alembic

This project uses [Alembic](https://alembic.sqlalchemy.org/en/latest/) for database migrations. This allows you to define your database schema using Python models (`SQLAlchemy`) and automatically generate SQL scripts to update your database tables.

## ⚠️ Prerequisite: Setup (First Time Only)

If you haven't initialized Alembic yet, follow these steps.

1.  **Navigate to backend directory**:
    ```bash
    cd backend
    ```

2.  **Initialize Alembic**:
    ```bash
    alembic init alembic
    ```

3.  **Configure `alembic.ini`**:
    Open `alembic.ini` and set the `sqlalchemy.url` line. For this project, since we use environment variables, it's better to configure this in `alembic/env.py`, but you can set a default here:
    ```ini
    sqlalchemy.url = postgresql+asyncpg://user:password@localhost/dbname
    ```

4.  **Configure `alembic/env.py` to see your models**:
    Open `backend/alembic/env.py` and modify it to import your models and Base.
    ```python
    from logging.config import fileConfig
    from sqlalchemy import engine_from_config
    from sqlalchemy import pool
    import asyncio
    from alembic import context
    
    # IMPORT YOUR MODELS HERE
    from app.db.base import Base
    from app.models import *  # Ensure all models are imported so Base.metadata finds them
    from app.core.config import settings

    # ... existing code ...

    # Set target metadata
    target_metadata = Base.metadata

    # Use settings.DATABASE_URL
    config.set_main_option("sqlalchemy.url", str(settings.DATABASE_URL))
    ```

---

## 🚀 Workflow: Adding a New Model

### Step 1: Create the Model
Create a new file in `backend/app/models/`, for example `todo.py`:

```python
from sqlalchemy import Column, String, Boolean, text
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base

class Todo(Base):
    __tablename__ = "todos"
    
    id = Column(UUID(as_uuid=True), primary_key=True, server_default=text("uuid_generate_v4()"))
    title = Column(String, nullable=False)
    is_completed = Column(Boolean, default=False)
```

### Step 2: Export the Model
Ensure your model is imported in `backend/app/models/__init__.py` so Alembic can "see" it:

```python
# backend/app/models/__init__.py
from .user import User
from .chat import ChatSession
from .todo import Todo # <--- Add this
```

### Step 3: Generate Migration Script
Run this command to compare your Python models against the current database schema.

```bash
cd backend
alembic revision --autogenerate -m "Add todo table"
```

A file will be created in `backend/alembic/versions/` (e.g., `1a2b3c4d5e6f_add_todo_table.py`).
**Review this file** to ensure it looks correct.

### Step 4: Apply the Migration
Update your actual database:

```bash
alembic upgrade head
```

---

## 🛠 Useful Commands

- **History**: See all migration scripts
  ```bash
  alembic history
  ```

- **Rollback**: Undo the last migration (e.g., if you made a mistake)
  ```bash
  alembic downgrade -1
  ```
