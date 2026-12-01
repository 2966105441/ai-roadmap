def count_file(path):
    with open(path,"r",encoding="utf-8") as f:
        lines = f.readlines()
        total = 0
        for line in lines:
            total += len(line.strip())
    return len(lines),total
n,chars = count_file("fruit.txt")
print(f"{n}行{chars}字")
            
