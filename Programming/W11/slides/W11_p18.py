# 製作精美的輸出結果　第18頁　如何讓原本看不見的空格現形？
amount = 90
s = f"{amount:5.0f}"
print(s.replace(" ", "·"))
print(len(s))
