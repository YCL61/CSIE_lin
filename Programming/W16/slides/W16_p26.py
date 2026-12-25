# Turtle繪圖工具（1）　第26頁　維持周長240，把正方形改成正六邊形。
import turtle as t
n = 6
for i in range(n):
    t.forward(240 / n)
    t.left(360 / n)
t.done()
