import requests
try:
    r = requests.get("http://127.0.0.1:8000/quote.json", timeout=5)
    print(r.json())
except requests.exceptions.ConnectionError:
    print("服务没开，先起 python -m http.server 8000")