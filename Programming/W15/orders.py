"""展場印刷站｜W15延伸。以三筆訂單測試，0代表略過。"""
def quote(price, qty, fee):
    return price * qty + fee


def order(kind, raw):
    if raw == "0":
        return 0
    if kind not in ("一般紙", "相紙") or raw not in ("1", "2", "3", "4", "5"):
        return None
    price = 35 if kind == "一般紙" else 60
    return quote(price, int(raw), 20)


def main():
    total = 0
    for i in range(1, 4):
        print(f"第{i}筆")
        kind = input("紙材（一般紙或相紙）：").strip()
        raw = input("張數（1至5，0略過）：").strip()
        cost = order(kind, raw)
        if cost is None:
            print("資料錯誤，本筆不計費。")
        elif cost == 0:
            print("已略過。")
        else:
            total += cost
            print(f"{kind} {raw}張，含包裝20元，本筆{cost}元")
        print(f"累計{total}元")


if __name__ == "__main__":
    main()
