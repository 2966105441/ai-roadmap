import json
rows = [("早饭",8),("地铁",4)]
with open("练习.json","w",encoding="utf-8") as f:
    json.dump(rows,f,ensure_ascii=False,indent=2)
with open("练习.txt","r",encoding="utf-8") as f:
    data=json.load(f)
    print(data,type(data))
    sum=0
    for k in data:
        sum += k[1]
    print(f"总计：",sum)