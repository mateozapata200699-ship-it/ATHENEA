import os

def run():
    pass

def handle_command(cmd):
    if cmd == "list" or cmd == "archivos":
        print("\n--- ATHENEA FILESYSTEM SCAN ---")
        print(f"DIRECTORY: {os.getcwd()}")
        print("-" * 30)
        
        # Listar archivos en la raíz y en la carpeta de módulos
        try:
            root_files = os.listdir('.')
            print("ROOT FILES:")
            for f in root_files:
                if os.path.isfile(f):
                    print(f"  [FILE] {f}")
            
            print("\nMODULES DETECTED:")
            mod_files = os.listdir('modules')
            for m in mod_files:
                if m.endswith('.py'):
                    print(f"  [MOD]  {m}")
        except Exception as e:
            print(f"Error access denied: {e}")
            
        print("-------------------------------")
        return True
    return False
