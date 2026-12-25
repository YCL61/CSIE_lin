# Turtle繪圖工具（1）　第32頁　海龜要從畫布左側開始，如何移動又不留下線？
import turtle as t
t.penup()
t.goto(-100, 0)
t.pendown()
for i in range(5):
    t.forward(80)
    t.left(72)
t.done()
