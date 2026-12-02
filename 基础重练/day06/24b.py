def count_file(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            lines = f.readlines()
            count = 0
            for line in lines:
                count += len(line.strip())
        return len(lines),count
    except FileNotFoundError:
        return 0,0
n, c = count_file("fruit.txt")
print(f"{n} 行 {c} 字")

n, c = count_file("不存在.txt")
print(f"{n} 行 {c} 字")   