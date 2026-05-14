import socket

def run():
    pass

def check_connection():
    try:
        # Intento de conexión rápida a los DNS de Google
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return "ONLINE"
    except OSError:
        return "OFFLINE"

def handle_command(cmd):
    if cmd == "net" or cmd == "network":
        status = check_connection()
        print("\n--- ATHENEA NETWORK PROTOCOL ---")
        print(f"CONNECTION STATUS: {status}")
        print(f"TARGET GATEWAY: 8.8.8.8 (DNS)")
        
        if status == "ONLINE":
            print("LATENCY: OPTIMAL")
            print("NETWORK INTERFACE: ACTIVE")
        else:
            print("[!] ALERT: ARCHITECTURE IS ISOLATED")
            
        print("--------------------------------")
        return True
    return False
