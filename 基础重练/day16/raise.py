def 算金额(text):
    try:
        return int(text)
    except ValueError:
        print("先记一笔：这条读不了 ->",text)
        raise

print(算金额("12元"))