from fastapi import APIRouter, HTTPException, Header
import jwt
import time

router = APIRouter()

SECRET = "SENTINELX_SECRET_KEY"  # demo secret

USERS = {
    "admin": {"password": "admin123", "role": "ADMIN"},
    "analyst": {"password": "analyst123", "role": "ANALYST"},
}

@router.post("/auth/login")
def login(payload: dict):
    username = payload.get("username")
    password = payload.get("password")

    if username not in USERS or USERS[username]["password"] != password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = jwt.encode(
        {"sub": username, "role": USERS[username]["role"], "exp": int(time.time()) + 3600},
        SECRET,
        algorithm="HS256",
    )

    return {"token": token, "role": USERS[username]["role"]}

@router.get("/auth/me")
def me(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    try:
        token = authorization.replace("Bearer ", "")
        decoded = jwt.decode(token, SECRET, algorithms=["HS256"])
        return {"user": decoded["sub"], "role": decoded["role"]}
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid/Expired token")
