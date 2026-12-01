def add_prefix(src,dst,prefix):
    with open(src,"r",encoding="utf-8") as f:
        lines = f.readlines()
    with open(dst,"w",encoding="utf-8") as out:
        for line in lines:
            out.write(prefix+line)
    return len(lines)
n = add_prefix("fruit.txt","fruit_out.txt",">>")
print(f"处理了{n}行")