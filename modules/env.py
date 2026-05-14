import datetime

def run():
    pass

def handle_command(cmd):
    if cmd == "env" or cmd == "entorno":
        now = datetime.datetime.now()
        print("\n--- ATHENEA ENVIRONMENT REPORT ---")
        print(f"LOCATION: BOGOTÁ, COLOMBIA")
        print(f"LOCAL TIME: {now.strftime('%H:%M:%S')}")
        print(f"DATE: {now.strftime('%d/%m/%Y')}")
        print("ZONE: UTC-5")
        print("STATUS: OPTIMAL")
        print("---------------------------------")
        return True
    return False
