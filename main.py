import os
import importlib

from modules.settings import Settings
from modules.logger import write_log
from modules.router import process_command
from modules.memory import remember_command

# =========================
# CONFIGURACIÓN GLOBAL
# =========================

config = Settings()

# =========================
# STARTUP SYSTEM
# =========================

write_log("ATHENEA SYSTEM INITIALIZED")

print("\n=========================")
print(" ATHENEA INITIALIZING ")
print("=========================\n")

print("[CONFIG RAW]")
print(config.config)

system = config.config.get("system", {})

print("\n[CONFIG TEST SAFE]")
print("Nombre:", system.get("name"))
print("Versión:", system.get("version"))
print("Modo:", system.get("mode"))

# =========================
# MODULE LOADER
# =========================

def load_modules():

    print("\n--- ATHENEA CORE ONLINE ---")
    print("Scanning modules...\n")

    if not os.path.exists('modules'):
        print("No modules folder found")
        return

    module_files = [
        f for f in os.listdir('modules')
        if f.endswith('.py')
    ]

    for file in module_files:

        module_name = file[:-3]

        try:

            module = importlib.import_module(
                f'modules.{module_name}'
            )

            if hasattr(module, 'run'):
                module.run()

        except Exception as e:

            print(f"[ERROR] {module_name}: {e}")

# =========================
# COMMAND ENGINE
# =========================

def command_engine():

    while True:

        command = input("ATHENEA > ").lower()

        # =========================
        # LOGGING
        # =========================

        write_log(f"COMMAND EXECUTED: {command}")

        # =========================
        # MEMORY
        # =========================

        remember_command(command)

        # =========================
        # ROUTER
        # =========================

        should_continue = process_command(command)

        if not should_continue:
            break

# =========================
# EXECUTION
# =========================

load_modules()

print("\n--- ATHENEA SYSTEM READY ---\n")

command_engine()
