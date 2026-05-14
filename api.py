from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

import sqlite3
import socket
import requests
import time
import datetime
import threading

# ====================================
# APP
# ====================================

app = FastAPI()

# ====================================
# CORS
# ====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ====================================
# DATABASE
# ====================================

connection = sqlite3.connect("athenea.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    domain TEXT,
    ip TEXT,
    status_code INTEGER,
    response_time REAL,
    risk_score INTEGER,
    risk_level TEXT,
    findings TEXT,
    created_at TEXT
)
""")

connection.commit()
connection.close()

# ====================================
# MODELS
# ====================================

class DomainData(BaseModel):
    domain: str

# ====================================
# MONITOR CONFIG
# ====================================

MONITOR_ACTIVE = False

MONITOR_DOMAINS = [
    "google.com",
    "nike.com.co",
    "maquillajetrendyshop.com"
]

MONITOR_INTERVAL = 30

# ====================================
# RISK ENGINE V2
# ====================================

def calculate_risk(
    status_code,
    response_time,
    headers,
    domain,
    final_url
):

    score = 0

    findings = []

    # STATUS CODE

    if status_code >= 500:
        score += 40
        findings.append("SERVER_ERROR")

    elif status_code >= 400:
        score += 25
        findings.append("CLIENT_ERROR")

    else:
        score += 5

    # RESPONSE TIME

    if response_time > 5:
        score += 35
        findings.append("VERY_SLOW")

    elif response_time > 2:
        score += 20
        findings.append("SLOW_RESPONSE")

    else:
        score += 5

    # SERVER HEADER

    if "server" not in headers:
        score += 15
        findings.append("SERVER_HIDDEN")

    else:

        server_name = headers.get("server", "").lower()

        if "apache" in server_name:
            findings.append("APACHE_SERVER")

        if "nginx" in server_name:
            findings.append("NGINX_SERVER")

        score += 5

    # SECURITY HEADERS

    security_headers = [
        "content-security-policy",
        "x-frame-options",
        "strict-transport-security",
        "x-content-type-options"
    ]

    missing_security = 0

    for sec in security_headers:

        if sec not in headers:
            missing_security += 1

    score += missing_security * 5

    if missing_security >= 3:
        findings.append("MISSING_SECURITY_HEADERS")

    # HTTPS CHECK

    if not final_url.startswith("https://"):
        score += 25
        findings.append("NO_HTTPS")

    # REDIRECT CHECK

    if domain not in final_url:
        score += 20
        findings.append("EXTERNAL_REDIRECT")

    # CONTENT TYPE

    content_type = headers.get("content-type", "").lower()

    if "text/html" not in content_type:
        score += 10
        findings.append("NON_HTML_RESPONSE")

    # LIMIT

    if score > 100:
        score = 100

    # LEVELS

    level = "LOW"

    if score >= 70:
        level = "HIGH"

    elif score >= 40:
        level = "MEDIUM"

    return {
        "score": score,
        "level": level,
        "findings": findings
    }

# ====================================
# ROOT
# ====================================

@app.get("/")
def root():

    return {
        "system": "ATHENEA",
        "status": "ONLINE"
    }

# ====================================
# DOMAIN ANALYSIS
# ====================================

@app.post("/domain")
def analyze_domain(data: DomainData):

    domain = data.domain

    ip = socket.gethostbyname(domain)

    start = time.time()

    response = requests.get(
        f"https://{domain}",
        timeout=5,
        allow_redirects=True
    )

    end = time.time()

    response_time = round(end - start, 2)

    headers = dict(response.headers)

    risk = calculate_risk(
        response.status_code,
        response_time,
        headers,
        domain,
        response.url
    )

    connection = sqlite3.connect("athenea.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO scans (
        domain,
        ip,
        status_code,
        response_time,
        risk_score,
        risk_level,
        findings,
        created_at
    )
    VALUES (?,?,?,?,?,?,?,?)
    """, (
        domain,
        ip,
        response.status_code,
        response_time,
        risk["score"],
        risk["level"],
        ",".join(risk["findings"]),
        str(datetime.datetime.now())
    ))

    connection.commit()
    connection.close()

    return {
        "domain": domain,
        "ip": ip,
        "status_code": response.status_code,
        "response_time": response_time,
        "risk_score": risk["score"],
        "risk_level": risk["level"],
        "findings": risk["findings"],
        "final_url": response.url
    }

# ====================================
# HISTORY
# ====================================

@app.get("/history")
def history():

    connection = sqlite3.connect("athenea.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT domain, risk_score, risk_level, findings, created_at
    FROM scans
    ORDER BY id DESC
    LIMIT 30
    """)

    data = cursor.fetchall()

    connection.close()

    return {"history": data}

# ====================================
# COMPARE
# ====================================

@app.get("/compare/{domain}")
def compare(domain: str):

    connection = sqlite3.connect("athenea.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT risk_score
    FROM scans
    WHERE domain = ?
    ORDER BY id DESC
    LIMIT 2
    """, (domain,))

    data = cursor.fetchall()

    connection.close()

    if len(data) < 2:
        return {"message": "Not enough data"}

    latest = data[0][0]
    previous = data[1][0]

    delta = latest - previous

    if delta > 10:
        trend = "RISK INCREASING"

    elif delta < -10:
        trend = "RISK DECREASING"

    else:
        trend = "STABLE"

    return {
        "latest_risk": latest,
        "previous_risk": previous,
        "delta": delta,
        "trend": trend
    }

# ====================================
# ALERT
# ====================================

@app.get("/alert/{domain}")
def alert(domain: str):

    connection = sqlite3.connect("athenea.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT risk_score
    FROM scans
    WHERE domain = ?
    ORDER BY id DESC
    LIMIT 2
    """, (domain,))

    data = cursor.fetchall()

    connection.close()

    if len(data) < 2:
        return {"alert": "INSUFFICIENT_DATA"}

    latest = data[0][0]
    previous = data[1][0]

    delta = latest - previous

    if delta >= 15:
        level = "CRITICAL"

    elif delta >= 5:
        level = "WARNING"

    elif delta <= -15:
        level = "POSITIVE"

    elif delta <= -5:
        level = "IMPROVING"

    else:
        level = "STABLE"

    return {
        "latest_risk": latest,
        "previous_risk": previous,
        "delta": delta,
        "alert_level": level
    }

# ====================================
# MONITOR LOOP
# ====================================

def monitor_loop():

    global MONITOR_ACTIVE

    while MONITOR_ACTIVE:

        try:

            for domain in MONITOR_DOMAINS:

                ip = socket.gethostbyname(domain)

                start = time.time()

                response = requests.get(
                    f"https://{domain}",
                    timeout=5,
                    allow_redirects=True
                )

                end = time.time()

                response_time = round(end - start, 2)

                headers = dict(response.headers)

                risk = calculate_risk(
                    response.status_code,
                    response_time,
                    headers,
                    domain,
                    response.url
                )

                connection = sqlite3.connect("athenea.db")
                cursor = connection.cursor()

                cursor.execute("""
                INSERT INTO scans (
                    domain,
                    ip,
                    status_code,
                    response_time,
                    risk_score,
                    risk_level,
                    findings,
                    created_at
                )
                VALUES (?,?,?,?,?,?,?,?)
                """, (
                    domain,
                    ip,
                    response.status_code,
                    response_time,
                    risk["score"],
                    risk["level"],
                    ",".join(risk["findings"]),
                    str(datetime.datetime.now())
                ))

                connection.commit()
                connection.close()

                print(
                    "[MONITOR]",
                    domain,
                    "RISK:",
                    risk["score"],
                    risk["findings"]
                )

        except Exception as e:

            print("[MONITOR ERROR]", e)

        time.sleep(MONITOR_INTERVAL)

# ====================================
# START MONITOR
# ====================================

@app.get("/monitor/start")
def start_monitor():

    global MONITOR_ACTIVE

    if not MONITOR_ACTIVE:

        MONITOR_ACTIVE = True

        thread = threading.Thread(
            target=monitor_loop
        )

        thread.start()

        return {
            "status": "MONITOR STARTED"
        }

    return {
        "status": "ALREADY RUNNING"
    }

# ====================================
# STOP MONITOR
# ====================================

@app.get("/monitor/stop")
def stop_monitor():

    global MONITOR_ACTIVE

    MONITOR_ACTIVE = False

    return {
        "status": "MONITOR STOPPED"
    }

# ====================================
# DASHBOARD
# ====================================

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():

    connection = sqlite3.connect("athenea.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT domain, risk_score, risk_level, findings, created_at
    FROM scans
    ORDER BY id DESC
    LIMIT 30
    """)

    data = cursor.fetchall()

    connection.close()

    total = len(data)

    high = len([
        d for d in data
        if d[1] >= 70
    ])

    medium = len([
        d for d in data
        if 40 <= d[1] < 70
    ])

    low = len([
        d for d in data
        if d[1] < 40
    ])

    rows = ""

    for r in data:

        color = "#22c55e"

        if r[1] >= 70:
            color = "#ef4444"

        elif r[1] >= 40:
            color = "#f59e0b"

        rows += f"""
        <tr style="color:{color}">
            <td>{r[0]}</td>
            <td>{r[1]}</td>
            <td>{r[2]}</td>
            <td>{r[3]}</td>
            <td>{r[4]}</td>
        </tr>
        """

    html = f"""
    <html>

    <head>

        <title>ATHENEA</title>

        <meta http-equiv="refresh" content="5">

        <style>

            body {{
                margin: 0;
                background: #0b1220;
                color: white;
                font-family: Arial;
                display: flex;
            }}

            .sidebar {{
                width: 220px;
                background: #111827;
                height: 100vh;
                padding: 20px;
            }}

            .sidebar h2 {{
                color: #38bdf8;
            }}

            .menu div {{
                padding: 12px;
                margin-bottom: 10px;
                background: #1f2937;
                border-radius: 8px;
            }}

            .main {{
                flex: 1;
                padding: 20px;
            }}

            .cards {{
                display: flex;
                gap: 15px;
                margin-bottom: 20px;
            }}

            .card {{
                flex: 1;
                background: #1f2937;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: #111827;
            }}

            th, td {{
                padding: 12px;
                border-bottom: 1px solid #222;
            }}

            th {{
                background: #1f2937;
            }}

        </style>

    </head>

    <body>

        <div class="sidebar">

            <h2>⚡ ATHENEA</h2>

            <div class="menu">
                <div>Dashboard</div>
                <div>Monitor</div>
                <div>Domains</div>
                <div>Status</div>
            </div>

        </div>

        <div class="main">

            <h1>ATHENEA Intelligence Engine</h1>

            <div class="cards">

                <div class="card">
                    TOTAL<br><br>{total}
                </div>

                <div class="card">
                    HIGH<br><br>{high}
                </div>

                <div class="card">
                    MEDIUM<br><br>{medium}
                </div>

                <div class="card">
                    LOW<br><br>{low}
                </div>

            </div>

            <table>

                <tr>
                    <th>Domain</th>
                    <th>Risk</th>
                    <th>Level</th>
                    <th>Findings</th>
                    <th>Time</th>
                </tr>

                {rows}

            </table>

        </div>

    </body>

    </html>
    """

    return html
