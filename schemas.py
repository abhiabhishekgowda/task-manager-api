from pydantic import BaseModel,Field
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
        ecamples=[False]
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