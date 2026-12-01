with open("hello.txt","a",encoding = "utf-8") as f:
    f.write("第四行\n")
with open("hello.txt","r",encoding = "utf-8") as f:
    lines = f.readlines()
    print(f"一共{len(lines)}行")
    total = 0
    for line in lines:
        total += len(line.strip())
    print(f"一共{total}字")
