# 讓撰寫程式更容易　第30頁　讓使用者自行決定是否需要包裝。
def quote(p, q, fee=20):
    return p * q + fee
print(quote(60, 1))
print(quote(60, 1, 0))
