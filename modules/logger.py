import datetime

LOG_FILE = "athenea_system.log"

def write_log(message):

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"[{timestamp}] {message}\n"

    with open(LOG_FILE, "a") as file:
        file.write(log_entry)

def run():
    print("---------------------------------")
    print("MODULE: LOGGER")
    print("STATUS: ACTIVE")
    print("---------------------------------")
