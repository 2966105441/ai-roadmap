import json
import os
from fetch import get_json

codes = []
for n in os.listdir("."):
    if n.startswith("quote") and n.endswith(".json"):
        codes.append(n[6:-5])
codes.sort()

rate = get_json("rate.json")["rate"]

results = []
for code in codes:
    try:
        q = get_json(f"quote_{code}.json")
        cny = q["price"] * rate
    except KeyError as e:
        print(f"跳过{code}:缺{e}")
        continue
    results.append({
        "name": q["name"],
        "code": q["code"],
        "price": q["price"],
        "cny": round(cny, 2),
    })
with open("币价.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"写了 {len(results)} 只 → 币价.json")

