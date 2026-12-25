# 像蜜蜂一樣嗡嗡嗡　第32頁　將採蜜任務改成達到4滴就回巢。
total = 0
for drops in [2, 2, 2]:
    total += drops
    if total >= 4:
        break
print(total)
