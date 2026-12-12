from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas import UserCreate, UserResponse
from app.database import TaskDatabase, get_db
from app.security import hash_password

router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)
def register_user(user: UserCreate, db: TaskDatabase = Depends(get_db)):
    # 1. Check if email already exists
    if db.get_user_by_email(user.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # 2. Check if username already exists
    if db.get_user_by_username(user.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )

    # 3. Hash the incoming plain password
    hashed_pwd = hash_password(user.password)

    # 4. Save to database using the HASHED password
    new_user = db.create_user(
        username=user.username,
        email=user.email,
        password=hashed_pwd
    )

    return new_user