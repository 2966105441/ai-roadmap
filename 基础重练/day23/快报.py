import json

with open("币价.json","r",encoding = "utf-8") as f:
    data = json.load(f)

code = "0700"
for r in data:
    if r["code"] == code + ".HK":
        print(f'{r["name"]}  {r["cny"]} CNY')
        break
else:
    print(f"没有{code}")

ranked = sorted(data,key=lambda r:r["cny"],reverse=True)
for r in ranked:
    print(f'{r["name"]}  {r["cny"]}')

over = [r["name"] for r in data if r["cny"] >= 100]
print(f"超过100的有{len(over)}只:{'.'.join(over)}")

total = sum(r["cny"] for r in data)
print(f"合计{round(total,2)}CNY，平均{round(total/len(data),2)}CNY")

print(f"最贵 {ranked[0]['name']} {ranked[0]['cny']}，最便宜 {ranked[-1]['name']} {ranked[-1]['cny']}")