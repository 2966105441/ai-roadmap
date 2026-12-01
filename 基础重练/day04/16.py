with open("hello2.txt","r",encoding="utf-8") as f:
    lines = f.readlines()
with open("hello2.txt","w",encoding="utf-8") as out:
    for line in lines:
        out.write(f"- {line}")
with open("hello2.txt","r",encoding="utf-8") as f:
    print(f.read())
