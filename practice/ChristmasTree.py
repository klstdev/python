import turtle as t

t.shape("turtle")

def draw_tree():
    t.color("green")
    t.begin_fill()
    for _ in range(3):
        t.forward(150)
        t.left(120)
    t.end_fill()
    t.forward(55)
    t.right(90)
    t.begin_fill()
    t.color("brown")
    for _ in range(3):
        t.forward(40)
        t.left(90)
    t.end_fill()
draw_tree()
