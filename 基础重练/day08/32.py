def clean(names):
    for i in range(len(names)):
        names[i] = names[i].strip()
raw = ["  苹果"," 香蕉"]
print(clean(raw))
print(raw)