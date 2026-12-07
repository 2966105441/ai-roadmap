import argparse
from ledger import Ledger
parser = argparse.ArgumentParser(description="记账小工具")
parser.add_argument("--add",nargs=2,metavar=("名称","金额"),help="加一笔，如--add 早饭 8")
parser.add_argument("--list",action="store_true",help="列出所有记录")
parser.add_argument("--total",action="store_true",help="只算合计")
parser.add_argument("--file",default="账本.txt",help="账本文件，默认账本.txt")
args = parser.parse_args()

if not (args.add or args.list or args.total):
    parser.print_help()
else:
    l = Ledger(args.file)
    l.load()
    for lineno,text in l.skipped:
        print(f"跳过第{lineno}行:{text}")

    if args.add:
        name,money = args.add
        l.add(name,money)
        l.save()
        print(f"已记一笔:{name}{money}")
    if args.list:
        l.show()
    if args.total:
        print("合计",l.total())
