items = [("苹果",12),("香蕉",5),("苹果",8),("橘子",3)]
total = {}
for name,money in items:
    total[name] = total.get(name,0) + money
print(total)
items = sorted(total.items(),key = lambda p:p[1],reverse = True)
for name,money in items:
    print(f"{name} {money}")