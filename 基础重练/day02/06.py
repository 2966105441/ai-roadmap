rows = [("alice",92),("bob",100),("christina",7)]
print(f"{'name':<12}{'score':>6}")
print("-"*18)
for name,score in rows:
    print(f"{name:<12}{score:>6}")