# Python程式語言概述　第30頁　用哪一筆資料能抓到先印再更新的錯誤？
count = 3
change = 1
print("舊值", count)
count = count + change
print("新值", count)
