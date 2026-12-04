import sys
cmd = sys.argv[1:]
print("命令行长这样：",cmd)

if "--total" in cmd:
    print("->用户要算合计")

if "--list" in cmd:
    print("->用户要列清单")

if "--add" in cmd:
    i = cmd.index("--add")
    name = cmd[i+1]
    money = cmd[i+2]
    print("->用户要加一笔：",name,money)