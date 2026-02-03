from fastapi import APIRouter
from app.database import get_logs

router = APIRouter()

@router.get("/logs")
def fetch_logs(limit: int = 50):
    return {"logs": get_logs(limit)}

