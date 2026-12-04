class Ledger:
    def __init__(self,path):
        self.path = path
        self.rows = []
    def load(self):
        try:
            with open(self.path,"r",encoding = "utf-8") as f:
                for line in f:
                    name,money = line.strip().split(",")
                    self.rows.append((name,(int(money))))
        except FileNotFoundError:
            pass
    def add(self,name,money):
        self.rows.append((name,int(money)))
    def save(self):
        with open(self.path,"w",encoding = "utf-8") as f:
            for name,money in self.rows:
                f.write(f"{name},{money}\n")
    def total(self):
        total = 0
        for rows in self.rows:
            total += rows[1]
        return total

l = Ledger("账本.txt")
l.load()
l.add("打车", 15)
l.save()
print(l.total())

