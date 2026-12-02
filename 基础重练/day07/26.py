class FileCounter:
    def __init__(self,path):
        self.path = path
    def count(self):
        with open(self.path,"r",encoding = "utf-8") as f:
            lines = f.readlines()
        return len(lines)
fc = FileCounter("fruit.txt")
print(fc.count(),"行")