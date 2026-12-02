class Counter:
    def __init__(self,name):
        self.name = name
        self.count = 0
    def add(self):
        self.count += 1
        return self.count
a = Counter("A")
b = Counter("B")
a.add()
a.add()
a.add()
b.add()
print(a.count)
print(b.count)