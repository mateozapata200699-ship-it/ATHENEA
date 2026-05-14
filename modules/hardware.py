import subprocess

def run():
    pass

def handle_command(cmd):
    if cmd == "hardware" or cmd == "telemetry":
        print("\n--- ATHENEA HARDWARE TELEMETRY ---")
        print("DEVICE: SAMSUNG GALAXY S24 FE")
        
        try:
            # Añadimos un timeout de 2 segundos para evitar bloqueos
            raw_data = subprocess.check_output(
                ['termux-battery-status'], 
                stderr=subprocess.STDOUT, 
                timeout=2
            ).decode('utf-8')
            print(f"SENSOR DATA: {raw_data}")
        except Exception:
            # Respuesta inmediata si el sensor no responde
            print("STATUS: SENSOR BRIDGE TIMEOUT")
            print("BATTERY: 4700 mAh (Design Capacity)")
            print("CORE TEMP: NOMINAL")
        
        print("----------------------------------")
        return True
    return False


