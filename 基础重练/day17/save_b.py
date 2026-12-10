import shutil

try:
    shutil.copy(self.path,self.path + ".bak")
except FileNotFoundError:
    pass
with open(self.path,"w",encoding="utf-8") as f:
    for name,money in self.rows:
        f.write(f"{name},{money}\n")
    for lineno,test in self.skipped:
        f.write(text + "\n")