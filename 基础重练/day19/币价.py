import requests
BASE = "http://127.0.0.1:8000"
r = requests.get(f"{BASE}/quote.json", timeout=5)
print(r.status_code)
quote = r.json()
print(quote)

r = requests.get(f"{BASE}/rate.json", timeout=5)
print(r.status_code)
rate = r.json()

cny = quote["price"] * rate["rate"]

print(f"{quote["name"]} {quote["code"]}")
print(f"{quote["price"]}HKD × {rate["rate"]} = {cny:.2f}CNY")

