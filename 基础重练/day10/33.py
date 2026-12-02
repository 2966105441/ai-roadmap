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

l = Ledger("账本.txt")
l.load()
print("读进来",len(l.rows),"条")