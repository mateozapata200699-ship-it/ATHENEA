import json
import os

MEMORY_FILE = "memory.json"

def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return {"history": []}

    with open(MEMORY_FILE, "r") as file:
        return json.load(file)

def analyze_usage():

    memory = load_memory()

    history = memory.get("history", [])

    total_commands = len(history)

    unique_commands = len(set(history))

    print("\n===== ANALYTICS REPORT =====\n")

    print("TOTAL COMMANDS:", total_commands)
    print("UNIQUE COMMANDS:", unique_commands)

    frequency = {}

    for cmd in history:

        frequency[cmd] = frequency.get(cmd, 0) + 1

    print("\nCOMMAND FREQUENCY:\n")

    for cmd, count in frequency.items():

        print(f"{cmd} -> {count}")

    print()

def run():

    print("---------------------------------")
    print("MODULE: ANALYTICS ENGINE")
    print("STATUS: ACTIVE")
    print("---------------------------------")
