# Turtle繪圖工具（2）　第15頁　同一個正方形畫了幾次（甲）
import turtle as t
n = 4
r = 12
for j in range(r):
    for i in range(n):
        t.forward(85)
        t.left(360 / n)
    t.left(360 / r)
t.done()
