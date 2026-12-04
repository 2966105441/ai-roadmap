import argparse

class Ledger:
    def __init__(self,path):
        self.path = path
        self.rows = []       #每行存成（名称,金额）两元组

    def load(self):
        try:
            with open(self.path,"r",encoding="utf-8") as f:
                for line in f:
                    try:
                        name,money = line.strip().split(",")
                        self.rows.append((name,int(money)))
                    except ValueError:
                        print("跳过坏行：",line.strip())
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

parser = argparse.ArgumentParser()
parser.add_argument("--add",nargs=2,metavar=("名称","金额"))
parser.add_argument("--total",action="store_true")
parser.add_argument("--list",action="store_true")
args = parser.parse_args()

l = Ledger("账本.txt")
l.load()

if args.add:
    name,money = args.add
    l.add(name,int(money))
    l.save()
if args.list:
    for name,money in l.rows:
        print(f"{name} {money}")
if args.total:
    print("合计",l.total())