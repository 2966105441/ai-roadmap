import json
class Coin:
    def __init__(self,name,cny):
        self.name = name
        self.cny = cny
    def show(self):
        print(f"{self.name}  {self.cny} CNY")

with open("币价.json","r",encoding="utf-8") as f:
    data = json.load(f)

for r in data:
    c = Coin(r["name"],r["cny"])
    c.show()
