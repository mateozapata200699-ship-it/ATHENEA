import requests

def domain_lookup(domain):

    try:

        response = requests.get(f"https://dns.google/resolve?name={domain}")

        data = response.json()

        print("\n===== DOMAIN DATA =====\n")

        print(data)

        print()

    except Exception as e:

        print("\nOSINT ERROR:", e, "\n")

def run():

    print("---------------------------------")
    print("MODULE: OSINT ENGINE")
    print("STATUS: ACTIVE")
    print("---------------------------------")
