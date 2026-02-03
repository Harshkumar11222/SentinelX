from fastapi import APIRouter
from datetime import datetime
from app.database import insert_log, insert_alert, get_failed_ssh_count
from telegram_notify import send_telegram_alert   # ✅ ADD THIS

router = APIRouter()

@router.post("/logs")
def ingest_log(payload: dict):
    log = payload.get("log")
    if not log:
        return {"error": "log is required"}

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # store log
    insert_log(log)

    # detection (SSH brute force)
    alert = None
    if "Failed password" in log and "from" in log:
        # extract ip
        parts = log.split("from")
        ip = parts[1].strip().split(" ")[0]

        # check count in last minute
        count = get_failed_ssh_count(ip)

        if count >= 5:
            alert = {
                "type": "SSH_BRUTE_FORCE",
                "ip": ip,
                "severity": "HIGH",
                "evidence": f"{count} failed logins in 60 seconds",
                "timestamp": ts
            }
            insert_alert(alert)

            # ✅ TELEGRAM ALERT (ADD HERE)
            send_telegram_alert(
                f"🚨 SentinelX Alert\n"
                f"Type: {alert['type']}\n"
                f"IP: {alert['ip']}\n"
                f"Severity: {alert['severity']}\n"
                f"Evidence: {alert['evidence']}\n"
                f"Time: {alert['timestamp']}"
            )

    return {
        "message": "Log stored ✅",
        "timestamp": ts,
        "alert": alert
    }
