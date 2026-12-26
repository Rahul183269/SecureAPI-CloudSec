
from fastapi import (
    FastAPI,
    HTTPException,
    status,
    Depends,
)
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials,
)

from app.schemas import UserRegister, UserLogin
from app.security import hash_password, verify_password
from app.auth import create_access_token, verify_access_token
from app.store import users_db


app = FastAPI(
    title="SecureAPI CloudSec Platform",
    description="A learning project for API security and cloud security.",
    version="1.0.0",
)


# HTTP Bearer authentication
bearer_scheme = HTTPBearer(auto_error=False)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "SecureAPI CloudSec Platform is running",
        "status": "healthy",
    }


# Health check
@app.get("/health")
def health_check():
    return {"status": "ok"}


# User registration
@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserRegister):

    if user.username in users_db:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already exists",
        )

    users_db[user.username] = {
        "username": user.username,
        "password_hash": hash_password(user.password),
    }

    return {
        "message": "User registered successfully"
    }


# User login
@app.post("/login")
def login(user: UserLogin):

    stored_user = users_db.get(user.username)

    if not stored_user or not verify_password(
        user.password,
        stored_user["password_hash"],
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    access_token = create_access_token(
        {"sub": stored_user["username"]}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }


# Verify authenticated user
def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    )
):

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = credentials.credentials

    payload = verify_access_token(token)

    if payload is None or not payload.get("sub"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    username = payload["sub"]

    user = users_db.get(username)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User no longer exists",
        )

    return user


# Protected user profile
@app.get("/users/me")
def read_current_user(
    current_user: dict = Depends(get_current_user)
):

    return {
        "username": current_user["username"],
        "message": "Authenticated access granted",
    }

