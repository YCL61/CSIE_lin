# Turtle繪圖工具（2）　第20頁　要讓四個正方形依序朝四個方向延伸，怎麼改？
import turtle as t
for j in range(4):
    for i in range(4):
        t.forward(80)
        t.left(90)
    t.left(90)
t.done()
