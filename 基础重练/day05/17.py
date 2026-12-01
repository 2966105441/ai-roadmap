def write_lines(path,lines):
    with open(path,"w",encoding="utf-8") as f:
        for line in lines:
            f.write(f"{line}\n")

write_lines("fruit.txt",["苹果","香蕉","橘子"])
print("完成")