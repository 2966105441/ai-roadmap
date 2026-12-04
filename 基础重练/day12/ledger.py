class Ledger:
    def __init__(self,path):
        self.path = path
        self.rows = []
    def load(self):
        try:
            with open(self.path,"r",encoding="utf-8") as f:
                for line in f.readlines():
                    try:
                        name,money = line.strip().split(",")
                        self.rows.append((name,int(money)))
                    except ValueError:
                        print("跳过坏行",line.strip())
        except FileNotFoundError:
            pass
    def add(self,name,money):
        self.rows.append((name,int(money)))
    def total(self):
        total = 0
        for row in self.rows:
            total += row[1]
        return total
    def save(self):
        with open(self.path,"w",encoding="utf-8") as f:
            for name,money in self.rows:
                f.write(f"{name},{money}\n")
if __name__ == "__main__":
    l = Ledger("账本.txt")
    print("ledger.py自己被运行了")



