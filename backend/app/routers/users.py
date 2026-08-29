from fastapi import APIRouter, HTTPException, status

from app.models.users import LoginRequest, UserCreate, UserRecord, UserResponse

router = APIRouter(prefix="/api", tags=["users"])

users: dict[str, UserRecord] = {}


@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate) -> UserResponse:
    email = payload.email.lower()
    if email in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="E-mail já cadastrado.",
        )
    users[email] = UserRecord(name=payload.name, email=email, password=payload.password)
    record = users[email]
    return UserResponse(name=record.name, email=record.email)


@router.post("/login")
def login(payload: LoginRequest) -> UserResponse:
    record = users.get(payload.email.lower())
    if record is None or record.password != payload.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos.",
        )
    return UserResponse(name=record.name, email=record.email)
