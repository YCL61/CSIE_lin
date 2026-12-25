# Turtle繪圖工具（2）　第21頁　固定角度偶爾也能正確（甲）
import turtle as t
n = 3
r = 8
for j in range(r):
    for i in range(n):
        t.forward(85)
        t.left(360 / n)
    t.left(360 / r)
t.done()
