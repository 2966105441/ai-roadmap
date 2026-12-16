import requests

BASE = "http://127.0.0.1:8000"

def get_json(name):
    try:
        r = requests.get(f"{BASE}/{name}", timeout=5)
    except requests.exceptions.ConnectionError:
        print("服务没开，先起python -m http.server 8000")
        raise SystemExit(1)

    if r.status_code != 200:
        return None
    return r.json()