from pydantic import BaseModel,Field,EmailStr
from typing import Optional

class TaskCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=50,
        description="The title of the task",
        examples=["Learn FastAPI"]
    )

    completed: bool = Field(
        default=False,
        description="Whether the task is completed",
        examples=[False]
    )

class TaskResponse(BaseModel):

    id: int = Field(
        description="The unique identifier of the task"
    )

    title: str = Field(
        description="The title of the task"
    )

    completed: bool = Field(
        description="Whether the task is completed"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 42,
                    "title": "Finish API documentation",
                    "completed": True
                }
            ]
        }
    }

class TaskUpdate(BaseModel):

    title: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=50,
        description="the title of the task",
    )

    completed: Optional[bool] = Field(
        default=None,
        description="Whether the task is completed"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Finish API documentation",
                    "completed": True
                }
            ]
        }
    }

class DeleteTaskResponse(BaseModel):
    message: str = Field(
        description="A message indicating the result of the deletion"
    )
    task_id: int = Field(
        description="The unique identifier of the deleted task"
    )
    
class UserCreate(BaseModel):
    username: str = Field(
        min_length=1, 
        max_length=50, 
        description="Create a new username",
        examples=["Abhishek"]
    )
    password: str = Field(
        min_length=2, 
        max_length=50, 
        description="The user password",
        examples=["abhi123"]
    )
    email: EmailStr = Field(
        description="The email of the user",
        examples=["abhishek@example.com"]
    )


class UserResponse(BaseModel):
    id: int = Field(description="The unique identifier of the user")
    username: str = Field(description="The name of the user")
    email: EmailStr = Field(description="The email of the user")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1, 
                    "username": "Abhishek", 
                    "email": "abhishek@example.com"
                }
            ]
        }
    }