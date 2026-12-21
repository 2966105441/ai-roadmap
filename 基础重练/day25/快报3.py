import argparse
import json

def main():
    with open("币价.json","r",encoding="utf-8") as f:
        data = json.load(f)
    p = argparse.ArgumentParser()
    p.add_argument('--top',type=int,default=3)
    p.add_argument('--json',action="store_true")
    args = p.parse_args()

    ranked = sorted(data, key=lambda r: r["cny"], reverse=True)

    if args.json:
        print(json.dumps(ranked[:args.top],ensure_ascii=False,indent=2))
        return
    for r in ranked[:args.top]:
        print(f"{r["name"]} {r["cny"]}")

if __name__ == "__main__":
    main()