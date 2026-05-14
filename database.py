import sqlite3

# =========================
# DATABASE
# =========================

connection = sqlite3.connect(
    "athenea.db"
)

cursor = connection.cursor()

# =========================
# USERS
# =========================

cursor.execute(
    """

    CREATE TABLE IF NOT EXISTS users (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE,

        password TEXT
    )

    """
)

# =========================
# SCANS
# =========================

cursor.execute(
    """

    CREATE TABLE IF NOT EXISTS scans (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        domain TEXT,

        ip TEXT,

        status_code INTEGER,

        response_time REAL,

        risk_score INTEGER,

        risk_level TEXT,

        created_at TEXT
    )

    """
)

connection.commit()

connection.close()

print(
    "ATHENEA DATABASE READY"
)
