class Counter:
    def __init__(self,name):
        self.name = name
        self.n = 0

    def add(self):
        self.n += 1
a = Counter("A")
b = Counter("B")

a.add()
a.add()
a.add()
b.add()

print(a.name,a.n)
print(b.name,b.n)