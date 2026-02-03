from fastapi import APIRouter
from app.database import get_blocked_ips

router = APIRouter()

@router.get("/blocked")
def blocked_list(limit: int = 100):
    return {"blocked_ips": get_blocked_ips()}

