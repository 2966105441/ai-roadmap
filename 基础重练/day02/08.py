raw = " Apple,Banana, cherry , apple"
parts = raw.split(",")
clean = [x.strip().lower() for x in parts]
print(clean)
clean.sort()
print("|".join(clean))

