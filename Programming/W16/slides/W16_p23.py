# Turtle繪圖工具（1）　第23頁　正方形能驗出角度公式嗎（乙）
import turtle as t
n = 4
for i in range(n):
    t.forward(60)
    t.left(180 - 360 / n)
t.done()
