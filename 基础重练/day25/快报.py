def main():
    import json
    import argparse

    with open("币价.json","r",encoding = "utf-8") as f:
        data = json.load(f)

    p = argparse.ArgumentParser()
    p.add_argument("--code",default = "1810")
    p.add_argument("--min",type=int,default=100)
    p.add_argument("--top",type=int,default=3)
    p.add_argument("--json",action="store_true")
    args = p.parse_args()

    if args.json:
        ranked = sorted(data, key=lambda r: r["cny"], reverse=True)
        print(json.dumps(ranked[:args.top], ensure_ascii=False, indent=2))
        return

    code = args.code
    for r in data:
        if r["code"] == code + ".HK":
            print(f'{r["name"]}  {r["cny"]} CNY')
            break
    else:
        print(f"没有{code}")

    ranked = sorted(data,key=lambda r:r["cny"],reverse=True)
    for r in ranked[:args.top]:
        print(f'{r["name"]}  {r["cny"]}')

    over = [r["name"] for r in data if r["cny"] >= args.min]
    print(f"超过{args.min}的有{len(over)}只:{'.'.join(over)}")

    total = sum(r["cny"] for r in data)
    print(f"合计{round(total,2)}CNY，平均{round(total/len(data),2)}CNY")

    print(f"最贵 {ranked[0]['name']} {ranked[0]['cny']}，最便宜 {ranked[-1]['name']} {ranked[-1]['cny']}")

if __name__ == "__main__":
    main()