def count_file(path):
    with open(path,"r",encoding="utf-8") as f:
        lines = f.readlines()
        count = 0
        for line in lines:
            count += len(line.strip())
    return len(lines),count
n,chars = count_file("fruit.txt")
print(f"{n}行{chars}字")