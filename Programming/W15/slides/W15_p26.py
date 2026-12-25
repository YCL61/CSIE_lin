# 像蜜蜂一樣嗡嗡嗡　第26頁　如何分開計算走訪次數與有收穫的次數？
visits = hits = 0
for drops in [4, 0, 6]:
    visits += 1
    if drops > 0:
        hits += 1
print(visits, hits)
