# 讓撰寫程式更容易　第24頁　把印刷和包裝分成兩個函式。
def subtotal(p, q):
    return p * q
def quote(p, q):
    return subtotal(p, q) + 20
print(quote(50, 4))
