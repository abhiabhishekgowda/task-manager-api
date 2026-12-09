from fastapi import APIRouter, HTTPException, status, Query, Depends
from app.database import TaskDatabase, get_db
from app.schemas import TaskCreate, TaskResponse, TaskUpdate, DeleteTaskResponse, UserResponse

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


# -------------------- CREATE TASK --------------------
@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Create a new task with the given title and completion status",
    response_description="Task created successfully",
    responses={500: {"description": "Database operation failed"}}
)
def create_task(task: TaskCreate, db: TaskDatabase = Depends(get_db)):
    return db.create_task(task.title, task.user_id,task.completed)


# -------------------- GET USER BY EMAIL ----------------
@router.get(
    "/user",
    response_model=UserResponse,
    summary="Get user information",
    responses={500: {"description": "Database operational failed"}}
)
def get_user_by_email(
    email: str = Query(description="The Email of the user"),
    db: TaskDatabase = Depends(get_db)
):
    user = db.get_user_by_email(email=email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# -------------------- GET ALL TASKS --------------------
@router.get(
    "",
    response_model=list[TaskResponse],
    summary="Get all tasks",
    description="Retrieve a list of all tasks with optional filtering and pagination",
    response_description="A list of tasks",
    responses={500: {"description": "Database operation failed"}}
)
def get_all_tasks(
    user_id: int = Query(description="The unique identifier of the user"),
    completed: bool | None = Query(default=None, description="Filter tasks by completion status"),
    search: str | None = Query(default=None, description="Search tasks by title"),
    limit: int = Query(default=10, ge=1, le=100, description="Maximum number of tasks returned"),
    skip: int = Query(default=0, ge=0, description="Number of tasks to skip"),
    db: TaskDatabase = Depends(get_db)
):
    return db.get_all_tasks(user_id=user_id, completed=completed, search=search, limit=limit, skip=skip)

# -------------------- GET ALL TASKS --------------------
@router.get(
    "",
    response_model=list[TaskResponse],
    summary="Get all tasks",
    description="Retrieve a list of all tasks with optional filtering and pagination",
    response_description="A list of tasks",
    responses={500: {"description": "Database operation failed"}}
)
def get_all_tasks(
    user_id: int = Query(
        description="The unique identifier of the user"
    ),
    completed: bool | None = Query(
        default=None,
        description="Filter tasks by completion status"
    ),
    search: str | None = Query(
        default=None,
        description="Search tasks by title"
    ),
    limit: int = Query(
        default=10, ge=1, le=100,
        description="Maximum number of tasks returned"
    ),
    skip: int = Query(
        default=0, ge=0,
        description="Number of tasks to skip"
    ),
    db: TaskDatabase = Depends(get_db)
):
    return db.get_all_tasks(user_id=user_id,completed=completed, search=search, limit=limit, skip=skip)


# -------------------- GET SINGLE TASK --------------------
@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    response_description="The requested task",
    responses={
        404: {"description": "Task not found"},
        500: {"description": "Database operation failed"}
    }
)
def get_task(task_id: int, user_id: int, db: TaskDatabase = Depends(get_db)):
    task = db.get_task(task_id, user_id) 
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


# -------------------- UPDATE TASK --------------------
@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    response_description="Task updated successfully",
    responses={
        404: {"description": "Task not found"},
        500: {"description": "Database operation failed"}
    }
)
def update_task(user_id: int, task_id: int, task_data: TaskUpdate, db: TaskDatabase = Depends(get_db)):
    updated_task = db.update_task(
        user_id=user_id,
        task_id=task_id,
        title=task_data.title,
        completed=task_data.completed
    )
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return updated_task


# -------------------- DELETE TASK --------------------
@router.delete(
    "/{task_id}",
    response_model=DeleteTaskResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete a task",
    description="Delete a task by its ID",
    response_description="Task deleted successfully",
    responses={
        404: {"description": "Task not found"},
        500: {"description": "Database operation failed"}
    }
)
def delete_task(user_id: int, task_id: int,db: TaskDatabase = Depends(get_db)):
    deleted = db.delete_task(user_id,task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return {
    "message": "Task deleted successfully",
    "task_id": task_id,
    "user_id": user_id
}
