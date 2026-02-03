from fastapi import APIRouter
from app.database import get_alerts, insert_alert
from utils.threatintel import enrich_ip
from telegram_notify import send_telegram_alert

router = APIRouter()

@router.get("/alerts")
def alerts(limit: int = 50):
    return {"alerts": get_alerts(limit)}

# ✅ NEW: Create alert + send telegram notification
@router.post("/alerts")
def create_alert(payload: dict):
    """
    payload example:
    {
      "type": "SSH_BRUTE_FORCE",
      "ip": "1.2.3.4",
      "severity": "HIGH",
      "evidence": "too many failed logins",
      "timestamp": "2026-01-18 16:10:00"
    }
    """
    # make sure fields exist
    alert = {
        "type": payload.get("type", "UNKNOWN"),
        "ip": payload.get("ip", "0.0.0.0"),
        "severity": payload.get("severity", "LOW"),
        "evidence": payload.get("evidence", ""),
        "timestamp": payload.get("timestamp", ""),
    }

    # ✅ Save into DB
    try:
        insert_alert(alert)
    except Exception as e:
        return {"ok": False, "error": str(e)}

    # ✅ Telegram notify
    send_telegram_alert(
        f"🚨 SentinelX Alert\n"
        f"Type: {alert['type']}\n"
        f"IP: {alert['ip']}\n"
        f"Severity: {alert['severity']}\n"
        f"Time: {alert['timestamp']}"
    )

    return {"ok": True, "alert": alert}

@router.get("/enrich/{ip}")
def enrich(ip: str):
    return enrich_ip(ip)

