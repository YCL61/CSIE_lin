# 撰寫你的第一個Python程式　第30頁　如何讓錯誤輸入得到可讀的回應？
raw = input("張數：").strip()
try:
    qty = int(raw)
    print(qty * 2)
except ValueError:
    print("請輸入整數")
