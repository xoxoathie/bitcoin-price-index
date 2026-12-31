import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

api_key = "YOUR_API_KEY"
headers = {"Authorization": f"Bearer {api_key}"}

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin", headers=headers)
    response.raise_for_status()
except requests.RequestException:
    sys.exit("Request failed")

price = float(response.json()["data"]["priceUsd"])
total = n * price

print(f"${total:,.4f}")
