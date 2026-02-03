import sqlite3
from datetime import datetime

DB_NAME = "sentinelx.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False, timeout=30)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # ✅ Logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        log TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    # ✅ Alerts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        ip TEXT NOT NULL,
        severity TEXT NOT NULL,
        evidence TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    # ✅ Blocked IPs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS blocked_ips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT NOT NULL,
        reason TEXT NOT NULL,
        mode TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# ✅ Insert log (dict-safe)
def insert_log(log):
    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ✅ If log comes as dict (Swagger mistake), convert to string
    if isinstance(log, dict):
        log = str(log)

    cursor.execute(
        "INSERT INTO logs (log, timestamp) VALUES (?, ?)",
        (str(log), timestamp)
    )

    conn.commit()
    conn.close()
    return True


def get_logs(limit=50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT log, timestamp FROM logs ORDER BY id DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()

    conn.close()
    return [{"log": r[0], "timestamp": r[1]} for r in rows]


# ✅ Store alert (dict-safe evidence)
def store_alert(alert: dict):
    conn = get_connection()
    cursor = conn.cursor()

    evidence = alert.get("evidence", "")
    if isinstance(evidence, dict):
        evidence = str(evidence)

    cursor.execute("""
        INSERT INTO alerts (type, ip, severity, evidence, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        str(alert.get("type", "UNKNOWN")),
        str(alert.get("ip", "N/A")),
        str(alert.get("severity", "LOW")),
        str(evidence),
        str(alert.get("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    ))

    conn.commit()
    conn.close()
    return True


def get_alerts(limit=50):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT type, ip, severity, evidence, timestamp
        FROM alerts
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "type": r[0],
            "ip": r[1],
            "severity": r[2],
            "evidence": r[3],
            "timestamp": r[4]
        }
        for r in rows
    ]


def block_ip(ip: str, reason="Bruteforce detected", mode="MOCK"):
    conn = get_connection()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO blocked_ips (ip, reason, mode, timestamp)
        VALUES (?, ?, ?, ?)
    """, (str(ip), str(reason), str(mode), timestamp))

    conn.commit()
    conn.close()
    return True

def get_blocked_ips():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ip, reason, mode, timestamp
        FROM blocked_ips
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return [
        {"ip": r[0], "reason": r[1], "mode": r[2], "timestamp": r[3]}
        for r in rows
    ]


# ✅ Backward compatible alias
def insert_alert(alert: dict):
    return store_alert(alert)

def get_failed_ssh_count(ip: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM logs
        WHERE log LIKE ?
        ORDER BY id DESC
        LIMIT 50
    """, (f"%Failed password%{ip}%",))

    count = cursor.fetchone()[0]
    conn.close()
    return count

