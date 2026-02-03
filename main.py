from fastapi import FastAPI
from app.database import init_db
from fastapi.middleware.cors import CORSMiddleware
from telegram_notify import send_telegram_alert
from routes.analytics import router as analytics_router
from routes.auth import router as auth_router





from routes.logs import router as logs_router
from routes.alerts import router as alerts_router
from routes.respond import router as respond_router
from routes.blocked import router as blocked_router
from routes.ingest import router as ingest_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}



@app.get("/test-telegram")
def test_telegram():
    ok = send_telegram_alert("✅ SentinelX Telegram working from backend!")
    return {"sent": ok}



init_db()   # ✅ this creates logs, alerts, blocked_ips tables

app.include_router(logs_router, prefix="/api")
app.include_router(alerts_router, prefix="/api")
app.include_router(respond_router, prefix="/api")
app.include_router(blocked_router, prefix="/api")
app.include_router(ingest_router, prefix="/api")
app.include_router(analytics_router, prefix="/api")
app.include_router(auth_router, prefix="/api")

