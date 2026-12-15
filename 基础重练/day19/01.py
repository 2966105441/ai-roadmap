import requests

r = requests.get("http://127.0.0.1:8000/quote.json", timeout=5)
print(r.status_code)
print(r.text)
print(r.json())
print(type(r.json()))