import logging
import argparse
from ledger import Ledger

logging.basicConfig(
    filename="ledger.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8"
)

parser = argparse.ArgumentParser(description="记账小工具")
parser.add_argument("--add",nargs=2,metavar=("名称","金额"),help="加一笔，如--add 早饭 8")
parser.add_argument("--list",action="store_true",help="列出所有记录")
parser.add_argument("--total",action="store_true",help="只算合计")
parser.add_argument("--file",default="账本.json",help="账本文件，默认账本.txt")
args = parser.parse_args()

if not (args.add or args.list or args.total):
    parser.print_help()
else:
    l = Ledger(args.file)
    l.load()

    if args.add:
        name,money = args.add
        try:
            l.add(name,money)
        except ValueError:
            logging.error("金额不是数字，这一笔没记上：%s",money)
            print(f"金额{money}不是数字，这一笔没记上")
        else:
            l.save()
            print(f"已记一笔:{name}{money}")
    if args.list:
        l.show()
    if args.total:
        print("合计",l.total())
