def count_a(path):
    with open(path,"r",encoding="utf-8") as f:
        lines = f.readlines()
        print(len(lines))
def count_b(path):
    with open(path,"r",encoding="utf-8") as f:
        lines = f.readlines()
    return len(lines)

x = count_a("fruit.txt")
print("A 拿到的是", x)

y = count_b("fruit.txt")
print("B 拿到的是", y)