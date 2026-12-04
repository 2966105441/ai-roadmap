import argparse
from ledger import Ledger
parser = argparse.ArgumentParser()
parser.add_argument("--add",nargs=2,metavar=("名称","金额"))
parser.add_argument("--list",action="store_true")
parser.add_argument("--total",action="store_true")
parser.add_argument("--file",default="账本.txt")
args = parser.parse_args()

l = Ledger(args.file)
l.load()

if args.add:
    name,money = args.add
    l.add(name,int(money))
    l.save()
if args.list:
    for name,money in l.rows:
        print(f"{name:<6}{money}")
if args.total:
    print("合计",l.total())

