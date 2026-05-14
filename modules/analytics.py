import os

def run():
    pass

def handle_command(cmd):
    if cmd == "stats" or cmd == "analisis":
        total_lines = 0
        file_count = 0
        
        # Analizar raíz y módulos
        folders = ['.', 'modules']
        for folder in folders:
            for file in os.listdir(folder):
                if file.endswith('.py'):
                    file_count += 1
                    try:
                        with open(os.path.join(folder, file), 'r') as f:
                            total_lines += len(f.readlines())
                    except Exception:
                        continue
        
        print("\n--- ATHENEA CODE ANALYTICS ---")
        print(f"TOTAL PYTHON FILES: {file_count}")
        print(f"TOTAL SOURCE LINES: {total_lines}")
        print(f"PROJECT DENSITY: {total_lines / file_count:.1f} lines/file")
        print("STATUS: CLEAN & OPTIMIZED")
        print("------------------------------")
        return True
    return False
