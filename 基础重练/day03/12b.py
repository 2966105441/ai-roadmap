names = ["bob","alice","bob","cherry","alice"]
need = []
for name in names:
    if name not in need:
        need.append(name)
print(f"去重后 {need}")
print(f"{len(names)} -> {len(need)}")