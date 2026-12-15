import argparse
import requests
from fetch import get_json

parser = argparse.ArgumentParser(description = "把港股股价换成人民币")
parser.add_argument("--code",default="1810",help="股票代码，不带 .HK，如1810或0700")
args = parser.parse_args()
BASE = "http://127.0.0.1:8000"
quote = get_json(f"quote_{args.code}.json")
if quote is None:
    print(f"没有{args.code}这个代码")
else:
    print(quote)

    r = requests.get(f"{BASE}/rate.json", timeout=5)
    print(r.status_code)
    rate = r.json()

    cny = quote["price"] * rate["rate"]

    print(f"{quote["name"]} {quote["code"]}")
    print(f"{quote["price"]}HKD × {rate["rate"]} = {cny:.2f}CNY")

