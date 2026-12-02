# names = [" 苹果 "," 香蕉","橘子  "]
# names1 = []
# for n in names:
#     names1.append(n.strip())
# print(names1)

names = [" 苹果 "," 香蕉","橘子  "]
clean = [n.strip() for n in names]
print(clean)