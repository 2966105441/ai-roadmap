class FileCounter:
    def __init__(self,path):
        self.path = path
    def count(self):
        try:
            with open(self.path,"r",encoding = "utf-8") as f:
                lines = f.readlines()
            return len(lines)
        except FileNotFoundError:
            return 0

fc1 = FileCounter("fruit.txt")
fc2 = FileCounter("111.txt")
print(fc1.count(),"行")
print(fc2.count(),"行")