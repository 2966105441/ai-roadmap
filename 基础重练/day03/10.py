stock = {'apple':3,'banana':2}
stock['cherry'] = 5
print(f"加cherry {stock}")
stock["apple"] = 4
print(f"改apple {stock}")
del stock['banana']
print(f"删banana {stock}")
print(f"cherry 在不在 {'cherry' in stock}")
print(f"grape取不到给0 {stock.get('grape',0)}")
print(f"所有名字 {list(stock.keys())}")
print(f"所有数量 {list(stock.values())}")