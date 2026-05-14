import random

responses = {

    "scan": [
        "Deep scan completed.",
        "Threat matrix clean.",
        "No anomalies detected."
    ],

    "status": [
        "All systems operational.",
        "ATHENEA running stable.",
        "Core integrity verified."
    ],

    "unknown": [
        "Command not recognized.",
        "Invalid instruction.",
        "ATHENEA could not interpret input."
    ]
}

def ai_response(command):

    if command in responses:

        print("\n" + random.choice(responses[command]) + "\n")

    else:

        print("\n" + random.choice(responses["unknown"]) + "\n")

def run():

    print("---------------------------------")
    print("MODULE: AI ENGINE")
    print("STATUS: ACTIVE")
    print("---------------------------------")
