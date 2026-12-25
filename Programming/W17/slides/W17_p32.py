# Turtle繪圖工具（2）　第32頁　外圈改成順時針，如何讓最後方向仍回正？
import turtle as t
for j in range(10):
    for i in range(5):
        t.forward(85)
        t.left(72)
    t.right(36)
t.done()
