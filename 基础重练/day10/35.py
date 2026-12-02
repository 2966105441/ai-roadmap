class Ledger:
    def __init__(self,path):
        self.path = path
        self.rows = []       #每行存成（名称,金额）两元组

    def load(self):
        try:
            with open(self.path,"r",encoding="utf-8") as f:
                for line in f:
                    name,money = line.strip().split(",")
                    self.rows.append((name,int(money)))
        except FileNotFoundError:
            pass
    def add(self,name,money):
        self.rows.append((name,money))

    def total(self):
        total = 0
        for row in self.rows:
            total += row[1]
        return total
    def save(self):
        with open(self.path,"w",encoding="utf-8") as f:
            for name,money in self.rows:
                f.write(f"{name},{int(money)}\n")

l = Ledger("账本.txt")
l.load()
l.add("早饭",8)
l.add("地铁",4)
l.save()
print("合计",l.total())