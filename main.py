import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

t = turtle.Turtle()
t.shape("turtle")
t.color("darkgreen")
t.pensize(3)
t.speed(3)

for i in range(4):
    t.forward(100)   
    t.right(90)


turtle.done()