import json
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
                self.rows = json.load(f)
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
            json.dump(self.rows, f, ensure_ascii=False, indent=2)

    def show(self):
        for i,(name,money) in enumerate(self.rows,1):
            print(f"{i:>2}.{name:<6}{money:>6}")
        print(f"    共{len(self.rows)}笔，合计{self.total()}")
if __name__ == "__main__":
    l = Ledger("账本.txt")
    print("ledger.py自己被运行了")