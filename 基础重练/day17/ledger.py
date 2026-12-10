import shutil
import logging
class Ledger:
    def __init__(self,path):
        self.path = path
        self.rows = []
        self.skipped = []            # ← 新增：记下哪几行读不了
    def load(self):
        try:
            with open(self.path,"r",encoding="utf-8") as f:
                for lineno,line in enumerate(f,1):
                    if not line.strip():
                        continue
                    try:
                        name,money = line.strip().split(",")
                        self.rows.append((name,int(money)))
                    except ValueError:
                        self.skipped.append((lineno,line.strip()))
                        logging.warning("跳过第 %d 行: %s",lineno,line.strip())
        except FileNotFoundError:
            pass
    def add(self,name,money):
        self.rows.append((name,int(money)))
    def total(self):
        return sum(m for _,m in self.rows)
    def save(self):
        try:
            shutil.copy(self.path,self.path + ".bak")
        except FileNotFoundError:
            pass
        with open(self.path,"w",encoding="utf-8") as f:
            for name,money in self.rows:
                f.write(f"{name},{money}\n")
            for lineno,text in self.skipped:
                f.write(text + "\n")

    def show(self):
        for i,(name,money) in enumerate(self.rows,1):
            print(f"{i:>2}.{name:<6}{money:>6}")
        print(f"    共{len(self.rows)}笔，合计{self.total()}")
if __name__ == "__main__":
    l = Ledger("账本.txt")
    print("ledger.py自己被运行了")