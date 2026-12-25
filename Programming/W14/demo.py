n = int(input("目前人數："))
if n < 0 or n > 30:
    print("請核對人數")
elif n == 30:
    print("額滿")
else:
    print(f"剩餘 {30-n} 位")
