# 讓撰寫程式更容易　第19頁　可重用的估價結果（甲）
def quote(price, qty):
    value = price * qty + 20
    return value

print(quote(50, 4))
