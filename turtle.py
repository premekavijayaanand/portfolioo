import turtle

t = turtle.Turtle()
t.speed(3)


for _ in range(4):
    t.forward(100)
    t.left(90)

t.penup()
t.goto(-150, 0)
t.pendown()

for _ in range(2):
    t.forward(150)
    t.left(90)
    t.forward(80)
    t.left(90)

t.penup()
t.goto(150, 0)
t.pendown()

for _ in range(3):
    t.forward(100)
    t.left(120)

turtle.done()
