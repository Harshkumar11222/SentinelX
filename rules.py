from datetime import datetime, timedelta

FAILED_ATTEMPTS = {}

def check_bruteforce(ip: str, event_type: str):
    """
    Detect brute force: 5+ failed logins from same IP in 60 sec
    """
    if not ip or event_type != "SSH_FAILED_LOGIN":
        return None

    now = datetime.now()

    if ip not in FAILED_ATTEMPTS:
        FAILED_ATTEMPTS[ip] = []

    FAILED_ATTEMPTS[ip].append(now)

    # Keep only last 60 seconds
    FAILED_ATTEMPTS[ip] = [t for t in FAILED_ATTEMPTS[ip] if t > now - timedelta(seconds=60)]

    if len(FAILED_ATTEMPTS[ip]) >= 5:
        return {
            "type": "SSH_BRUTE_FORCE",
            "ip": ip,
            "severity": "HIGH",
            "evidence": f"{len(FAILED_ATTEMPTS[ip])} failed logins in 60 seconds",
            "timestamp": now.strftime("%Y-%m-%d %H:%M:%S")
        }

    return None
