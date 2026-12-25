# 程式會轉彎　第27頁　兩個條件都成立時（乙）
n = 30
if n < 0 or n > 30:
    print("請核對")
elif n >= 27:
    print("即將額滿")
elif n == 30:
    print("額滿")
else:
    print("剩餘", 30 - n, "位")
