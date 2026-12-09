def c(x):
    return 10/x
def b(x):
    return c(x)
def a(x):
    return b(x)
try:
    print(a(0))
except Exception as e:
    print("抓到了：",e)
print("程序继续，这次我能告诉你发生了什么")
