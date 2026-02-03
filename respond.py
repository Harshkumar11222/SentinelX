from fastapi import APIRouter
from datetime import datetime
import platform
import subprocess
from fastapi import Header, HTTPException
import jwt


from app.database import block_ip as db_block_ip   # ✅ DB function rename

SECRET = "SENTINELX_SECRET_KEY"

router = APIRouter()

def block_ip_linux(ip: str):
    cmd = ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"]
    subprocess.run(cmd, check=False)

# ✅ API ROUTE
@router.post("/block")
def block_ip(payload: dict, authorization: str = Header(None)):

    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.replace("Bearer ", "")
    try:
        decoded = jwt.decode(token, SECRET, algorithms=["HS256"])
        if decoded.get("role") != "ADMIN":
            raise HTTPException(status_code=403, detail="Only ADMIN allowed")
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    # ✅ existing logic continues
    ip = payload.get("ip")
    reason = payload.get("reason", "manual block")

    # 👇 yaha niche tumhara existing block logic rahega
    # block_ip_in_system(ip, reason) / insert_blocked_ip(ip, reason) etc...

    return {"ok": True, "ip": ip, "reason": reason}
