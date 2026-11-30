raw = " Apple, Banana, cherry, apple"
parts = raw.split(",")
print(parts)
clean = [part.strip().lower() for part in parts]
print(clean)
clean.sort()
print('|'.join(clean))