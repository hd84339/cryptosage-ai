import requests

url = "https://gamma-api.polymarket.com/markets?limit=1"

try:
    print("Connecting...")

    r = requests.get(url, timeout=60)

    print("Status Code:", r.status_code)

    print(r.text[:300])

except Exception as e:
    print(e)