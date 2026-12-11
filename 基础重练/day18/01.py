import json
rows = [("早饭",8),("地铁",4)]
print(json.dumps(rows))
print(json.dumps(rows,ensure_ascii=False))
print(json.dumps(rows,ensure_ascii=False,indent=2))

back = json.loads(json.dumps(rows,ensure_ascii=False))
print(back)
print(type(back[0]))