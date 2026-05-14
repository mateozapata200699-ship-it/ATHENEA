import json
import os

MEMORY_FILE = "memory.json"

# =========================
# CREATE MEMORY FILE
# =========================

def initialize_memory():

    if not os.path.exists(MEMORY_FILE):

        base_memory = {
            "history": [],
            "last_command": None
        }

        with open(MEMORY_FILE, "w") as file:

            json.dump(base_memory, file, indent=4)

# =========================
# LOAD MEMORY
# =========================

def load_memory():

    initialize_memory()

    with open(MEMORY_FILE, "r") as file:

        return json.load(file)

# =========================
# SAVE MEMORY
# =========================

def save_memory(memory):

    with open(MEMORY_FILE, "w") as file:

        json.dump(memory, file, indent=4)

# =========================
# ADD COMMAND
# =========================

def remember_command(command):

    memory = load_memory()

    memory["last_command"] = command

    memory["history"].append(command)

    save_memory(memory)

# =========================
# SHOW MEMORY
# =========================

def show_memory():

    memory = load_memory()

    print("\n===== MEMORY STATUS =====\n")

    print("LAST COMMAND:")
    print(memory["last_command"])

    print("\nCOMMAND HISTORY:\n")

    for cmd in memory["history"][-10:]:

        print("-", cmd)

    print()

# =========================
# MODULE STATUS
# =========================

def run():

    print("---------------------------------")
    print("MODULE: MEMORY ENGINE")
    print("STATUS: ACTIVE")
    print("---------------------------------")
