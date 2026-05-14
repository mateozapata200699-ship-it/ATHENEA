import json
import os
import datetime

PROFILE_FILE = "profile.json"

# =========================
# INITIALIZE PROFILE
# =========================

def initialize_profile():

    if not os.path.exists(PROFILE_FILE):

        profile_data = {

            "username": "Mateo",
            "role": "Founder",
            "access_level": "Engineer-Level-1",
            "session_start": str(datetime.datetime.now())
        }

        with open(PROFILE_FILE, "w") as file:

            json.dump(profile_data, file, indent=4)

# =========================
# LOAD PROFILE
# =========================

def load_profile():

    initialize_profile()

    with open(PROFILE_FILE, "r") as file:

        return json.load(file)

# =========================
# SHOW PROFILE
# =========================

def show_profile():

    profile = load_profile()

    print("\n===== ACTIVE PROFILE =====\n")

    print("USERNAME:", profile["username"])
    print("ROLE:", profile["role"])
    print("ACCESS:", profile["access_level"])
    print("SESSION:", profile["session_start"])

    print()

# =========================
# MODULE STATUS
# =========================

def run():

    print("---------------------------------")
    print("MODULE: PROFILE ENGINE")
    print("STATUS: ACTIVE")
    print("---------------------------------")
