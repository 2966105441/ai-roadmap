import requests

r = requests.get("http://127.0.0.1:8000/nope.json", timeout=5)

print(r.ok)                 # 404 → False
try:
    r.raise_for_status()      # 404 → 直接抛错
except requests.exceptions.HTTPError as e:
    print(e)