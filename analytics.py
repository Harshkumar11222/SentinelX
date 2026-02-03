from fastapi import APIRouter
from collections import Counter
from datetime import datetime, timedelta
from app.database import get_alerts

router = APIRouter()

@router.get("/analytics/summary")
def analytics_summary():
    alerts = get_alerts(500) or []

    # ✅ total + severity counts
    total = len(alerts)
    severity_counts = Counter([a.get("severity", "UNKNOWN") for a in alerts])

    # ✅ top IPs
    ip_counts = Counter([a.get("ip", "UNKNOWN") for a in alerts])
    top_ips = [{"ip": ip, "count": c} for ip, c in ip_counts.most_common(5)]

    # ✅ timeline (last 60 minutes)
    now = datetime.now()
    start = now - timedelta(minutes=60)

    buckets = {}
    for i in range(61):
        t = (start + timedelta(minutes=i)).strftime("%H:%M")
        buckets[t] = 0

    for a in alerts:
        ts = a.get("timestamp")
        if not ts:
            continue
        try:
            dt = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
            if dt >= start:
                key = dt.strftime("%H:%M")
                if key in buckets:
                    buckets[key] += 1
        except:
            continue

    timeline = [{"time": t, "count": buckets[t]} for t in buckets.keys()]

    return {
        "total_alerts": total,
        "severity": dict(severity_counts),
        "top_ips": top_ips,
        "timeline": timeline
    }
