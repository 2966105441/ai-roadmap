import json

RATH = 0.9213

def to_cny(price):
    return round(price*RATH,2)


def report(data):
    total = 0
    over = []
    for r in data:
        cny = to_cny(r["price"])
        total += r["price"]
        if cny > 100:
            over.append(r["name"])
        print(f'{r["name"]}  {cny}  CNY')
    print(f"合计 {round(total,2)} CNY")
    print(f"超过100的有 {len(over)} 只：{','.join(over)}")

with open("币价.json","r",encoding="utf-8") as f:
    report(json.load(f))