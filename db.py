import sqlite3

# =========================
# DATABASE CONNECTION
# =========================

connection = sqlite3.connect(
    "athenea.db"
)

cursor = connection.cursor()

# =========================
# CREATE USERS TABLE
# =========================

cursor.execute("""

CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE,

    password TEXT
)

""")

# =========================
# DEFAULT USER
# =========================

try:

    cursor.execute(

        """

        INSERT INTO users (
            username,
            password
        )

        VALUES (?, ?)

        """,

        ("admin", "athenea")
    )

except:

    pass

# =========================
# SAVE CHANGES
# =========================

connection.commit()

connection.close()

print("DATABASE READY")
