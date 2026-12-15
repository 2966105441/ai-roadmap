import os
import argparse
from fetch import get_json

codes = []
for n in os.listdir("."):
    if n.startswith("quote_") and n.endswith(".json"):
        codes.append(n[6:-5])
codes.sort()
print(codes)

parser = argparse.ArgumentParser(description = "把港股股价换成人民币")
parser.add_argument("--code",default="1810",choices=codes,help="股票代码，不带 .HK，如1810或0700")
args = parser.parse_args()
BASE = "http://127.0.0.1:8000"
quote = get_json(f"quote_{args.code}.json")
if quote is None:
    print(f"没有{args.code}这个代码")
else:
    rate = get_json("rate.json")
    cny = quote["price"] * rate["rate"]

    print(f"{quote["name"]} {quote["code"]}")
    print(f"{quote["price"]}HKD × {rate["rate"]} = {cny:.2f}CNY")

