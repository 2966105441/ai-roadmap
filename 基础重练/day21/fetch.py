import requests

BASE = "http://127.0.0.1:8000"

def get_json(name):
    r = requests.get(f"{BASE}/{name}", timeout=5)
    if r.status_code != 200:
        return None
    return r.json()