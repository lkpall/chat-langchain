import secrets

import bcrypt
from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from itsdangerous import BadSignature, URLSafeTimedSerializer

from app.models.users import LoginRequest, UserCreate, UserRecord, UserResponse
from app.state import state

router = APIRouter(prefix="/api", tags=["users"])

users: dict[str, UserRecord] = {}

SESSION_COOKIE_NAME = "session_id"
SESSION_MAX_AGE_SECONDS = 60 * 60 * 24  # 1 dia

# Chave de assinatura do cookie de sessão, gerada em memória na subida do
# processo: reiniciar o backend invalida todas as sessões, o que é aceitável
# para esta demo (veja .claude/rules/security.md).
_session_serializer = URLSafeTimedSerializer(secrets.token_urlsafe(32), salt="session-cookie")


def _set_session_cookie(response: Response, session_id: str) -> None:
    signed_value = _session_serializer.dumps(session_id)
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=signed_value,
        httponly=True,
        samesite="lax",
        # secure=False porque o dev server roda em http://localhost; em
        # produção atrás de TLS isso deveria ser True.
        secure=False,
        max_age=SESSION_MAX_AGE_SECONDS,
    )


def _read_session_id(request: Request) -> str | None:
    signed_value = request.cookies.get(SESSION_COOKIE_NAME)
    if signed_value is None:
        return None
    try:
        return _session_serializer.loads(signed_value, max_age=SESSION_MAX_AGE_SECONDS)
    except BadSignature:
        return None


def get_current_user(request: Request) -> UserRecord:
    session_id = _read_session_id(request)
    email = state.sessions.get(session_id) if session_id is not None else None
    record = users.get(email) if email is not None else None
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Não autenticado.",
        )
    return record


@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate) -> UserResponse:
    email = payload.email.lower()
    if email in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="E-mail já cadastrado.",
        )
    password_hash = bcrypt.hashpw(payload.password.encode(), bcrypt.gensalt()).decode()
    users[email] = UserRecord(name=payload.name, email=email, password_hash=password_hash)
    record = users[email]
    return UserResponse(name=record.name, email=record.email)


@router.post("/login")
def login(payload: LoginRequest, response: Response) -> UserResponse:
    record = users.get(payload.email.lower())
    if record is None or not bcrypt.checkpw(
        payload.password.encode(), record.password_hash.encode()
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos.",
        )
    session_id = secrets.token_urlsafe(32)
    state.sessions[session_id] = record.email
    _set_session_cookie(response, session_id)
    return UserResponse(name=record.name, email=record.email)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(request: Request, response: Response) -> None:
    session_id = _read_session_id(request)
    if session_id is not None:
        state.sessions.pop(session_id, None)
    response.delete_cookie(SESSION_COOKIE_NAME)


@router.get("/me")
def me(current_user: UserRecord = Depends(get_current_user)) -> UserResponse:
    return UserResponse(name=current_user.name, email=current_user.email)
