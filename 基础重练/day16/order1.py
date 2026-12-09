try:
    int("abc")
except Exception:
    print("A:被Exception抓走了")
except ValueError:
    print("B:被ValueError抓走了")