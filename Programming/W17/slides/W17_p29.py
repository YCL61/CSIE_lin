# Turtle繪圖工具（2）　第29頁　回到原點卻沒有回正（乙）
import turtle as t
n = 5
r = 10
for j in range(r):
    for i in range(n):
        t.forward(85)
        t.left(360 / n)
    t.left(45)
t.done()
