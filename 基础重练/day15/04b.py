error = []
with open("ledger.log","r",encoding="utf-8") as f:
    for line in f.readlines():
        if "ERROR" in line:
            error.append(line)
            print(line.strip())
print(f"一共有{len(error)}条错误")
