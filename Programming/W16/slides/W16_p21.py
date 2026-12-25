# Turtle繪圖工具（1）　第21頁　正方形能驗出角度公式嗎（甲）
import turtle as t
n = 4
for i in range(n):
    t.forward(60)
    t.left(360 / n)
t.done()
