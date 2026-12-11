import json

with open("坏.json","w",encoding = "utf-8") as f:
    f.write('''[
  ["早饭", 8],
  ["地铁", "abc"]
]''')
try:
    with open("坏.json","r",encoding="utf-8") as f:
        data = json.load(f)
        print(sum(m for _,m in data))
except json.JSONDecodeError as e:
    print(e)