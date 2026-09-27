from fastapi import APIRouter, HTTPException, status, Depends
from schemas import UserCreate, UserResponse
from database import TaskDatabase, get_db

router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Register a new user with a username, email, and password",
    response_description="User registered successfully",
    responses={500: {"description": "Database operation failed"}}
)
def register_user(user: UserCreate, db: TaskDatabase = Depends(get_db)):
    existing_user = db.get_user_by_email(user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    new_user = db.create_user(user.username, user.email, user.password)
    return new_user