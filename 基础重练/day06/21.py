try:
    with open("fruit.txt","r",encoding="utf-8") as f:
        print(len(f.readlines()),"行")
except FileNotFoundError:
    print("文件找不到")
print("程序继续跑") 