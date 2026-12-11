import json
rows = []
skipped = []

with open("账本.txt","r",encoding = "utf-8") as f:
    for lineno,line in enumerate(f,1):
        if not line.strip():
            continue
        try:
            name,money = line.strip().split(",")
            rows.append([name,int(money)])
        except ValueError:
            skipped.append(f"第{lineno}行 {line.strip()}")
with open("账本.json","w",encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)

with open("坏行.txt","w",encoding="utf-8") as f:
    for s in skipped:
        f.write(s + "\n")