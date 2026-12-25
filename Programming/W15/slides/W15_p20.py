# 像蜜蜂一樣嗡嗡嗡　第20頁　怎麼同時記錄花朵編號和累計滴數？
total = 0
for i, drops in enumerate([3, 5, 2], 1):
    total += drops
    print(i, total)
