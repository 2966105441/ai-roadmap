import argparse
import json
with open("币价.json","r",encoding="utf-8") as f:
    data = json.load(f)

p = argparse.ArgumentParser()
p.add_argument("--code",default="1810")
p.add_argument("--top",type=int,default=2)
args = p.parse_args()

code = args.code
for r in data:
    if r["code"] == code + ".HK":
        print(f'{r["name"]}  {r["cny"]} CNY')

ranked = sorted(data,key=lambda r:r["cny"],reverse=True)
for r in ranked[:args.top]:
    print(f'{r["name"]}  {r["cny"]}')