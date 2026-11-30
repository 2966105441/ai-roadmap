names = ["bob","alice","bob","cherry","alice"]
seen = []
for x in names:
    if x not in seen:
        seen.append(x)
print(f"去重后{seen}")
print(f"{len(names)} -> {len(seen)}")