def add_prefix(src,dst,prefix):
    with open(src,"r",encoding="utf-8") as f:
        lines = f.readlines()
    with open(dst,"w",encoding="utf-8") as out:
        for line in lines:
            out.write(prefix+line)
    return len(lines)
add_prefix("fruit.txt","fruit_out2.txt",">>")