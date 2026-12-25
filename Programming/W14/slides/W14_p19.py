# 程式會轉彎　第19頁　提醒線設在第幾人（甲）
n = 26
if n < 0 or n > 30:
    print("請核對")
elif n == 30:
    print("額滿")
elif n >= 27:
    print("即將額滿")
else:
    print("剩餘", 30 - n, "位")
