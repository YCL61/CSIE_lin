# Turtle繪圖工具（2）　第26頁　把重複次數改成6，仍要均勻分配一圈。
import turtle as t
r = 6
for j in range(r):
    for i in range(3):
        t.forward(70)
        t.left(120)
    t.left(360 / r)
t.done()
