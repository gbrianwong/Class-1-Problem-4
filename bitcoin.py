import sys
import requests

# Check command-line argument
if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

# Query the CoinCap API
try:
    API_KEY = "2311fcec9251702978bf7b40b148a5fe0505c4af154c707dc13ae0d5f7b3e222"
    response = requests.get(f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}")
    data = response.json()
    price = float(data["data"]["priceUsd"])
    print(f"${n * price:,.4f}")
except requests.RequestException:
    sys.exit("Network error")