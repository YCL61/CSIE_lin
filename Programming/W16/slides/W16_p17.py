# Turtle繪圖工具（1）　第17頁　三角形的外角（乙）
import turtle as t
n = 3
for i in range(n):
    t.forward(100)
    t.left(180 - 360 / n)
t.done()
