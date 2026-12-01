with open("hello.txt","r",encoding = "utf-8") as f:
     lines = f.readlines()
     for i,line in enumerate(lines,1):
         print(f"{i}.{line.strip()}")