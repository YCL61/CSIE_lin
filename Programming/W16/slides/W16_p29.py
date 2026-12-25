# Turtle繪圖工具（1）　第29頁　五邊形的閉合條件（乙）
import turtle as t
n = 5
for i in range(n):
    t.forward(80)
    t.left(180 - 360 / n)
t.done()
