import os

codes = []
for n in os.listdir("."):
    if n.startswith("quote_") and n.endswith(".json"):
        codes.append(n[6:-5])
codes.sort()
print(codes)