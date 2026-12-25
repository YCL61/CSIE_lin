# 讓撰寫程式更容易　第13頁　函式交回了什麼（甲）
def quote(price, qty):
    value = price * qty + 20
    return value

print(quote(35, 3))
