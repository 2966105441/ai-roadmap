"""todo.py —— 把 notes.json 变成能天天用的待办清单"""
import argparse, json, os
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
from client import extract, SHOTS


def load() -> list:
    if not os.path.exists("notes.json"):
        return []
    with open("notes.json", encoding="utf-8") as f:
        return json.load(f)


def save(items):
    with open("notes.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


parser = argparse.ArgumentParser()
parser.add_argument("cmd", nargs="?", default="list")
parser.add_argument("arg", nargs="*")
args = parser.parse_args()

items = sorted(load(), key=lambda x: x["due"])      # 读出来就按截止日排好
if args.cmd == "add":
    items.append(extract(" ".join(args.arg), SHOTS))
    items.sort(key=lambda x: x["due"])      # 新加的那条当场归位
    save(items)
elif args.cmd == "done":
    items[int(args.arg[0]) - 1]["done"] = True
    save(items)

for i, it in enumerate(items, 1):
    print(f"[{'x' if it['done'] else ' '}] {i}. {it['title']} · {it['due']}")
