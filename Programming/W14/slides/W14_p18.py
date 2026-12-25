# 程式會轉彎　第18頁　把合法性檢查獨立成一個函式。
def valid(n):
    return 0 <= n <= 30
print(valid(-1), valid(0))
print(valid(30), valid(31))
