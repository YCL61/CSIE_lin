# 程式會轉彎　第15頁　有效範圍的兩端（乙）
n = 31
if n < 0 or n > 30:
    print("請核對")
elif n == 30:
    print("額滿")
elif n >= 27:
    print("即將額滿")
else:
    print("剩餘", 30 - n, "位")
