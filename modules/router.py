from modules.logger import write_log
from modules.memory import show_memory
from modules.profile import show_profile
from modules.analytics_engine import analyze_usage
from modules.ai_engine import ai_response
from modules.osint import domain_lookup

# =========================
# COMMAND ROUTER
# =========================

def process_command(command):

    # =========================
    # HELP
    # =========================

    if command == "help":

        print("\nAVAILABLE COMMANDS:")
        print("help")
        print("status")
        print("scan")
        print("logs")
        print("memory")
        print("profile")
        print("analytics")
        print("domain <site>")
        print("clear")
        print("exit\n")

    # =========================
    # STATUS
    # =========================

    elif command == "status":

        ai_response("status")

    # =========================
    # SCAN
    # =========================

    elif command == "scan":

        ai_response("scan")

    # =========================
    # LOGS
    # =========================

    elif command == "logs":

        print("\n===== LOGS =====\n")

        try:

            with open("athenea_system.log", "r") as file:

                logs = file.readlines()

                for line in logs[-10:]:

                    print(line.strip())

        except Exception as e:

            print(e)

        print()

    # =========================
    # MEMORY
    # =========================

    elif command == "memory":

        show_memory()

    # =========================
    # PROFILE
    # =========================

    elif command == "profile":

        show_profile()

    # =========================
    # ANALYTICS
    # =========================

    elif command == "analytics":

        analyze_usage()

    # =========================
    # DOMAIN LOOKUP
    # =========================

    elif command.startswith("domain "):

        domain = command.split(" ", 1)[1]

        domain_lookup(domain)

    # =========================
    # CLEAR
    # =========================

    elif command == "clear":

        print("\033c", end="")

    # =========================
    # EXIT
    # =========================

    elif command == "exit":

        print("\nSHUTTING DOWN...\n")

        write_log("SYSTEM SHUTDOWN")

        return False

    # =========================
    # UNKNOWN
    # =========================

    else:

        ai_response("unknown")

    return True
