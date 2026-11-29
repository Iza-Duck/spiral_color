import turtle

colors = ['red', 'yellow', 'green', 'violet', 'blue']
t = turtle.Pen()
t.speed(0)
turtle.bgcolor('black')




for x in range(200):
    t.pencolor(colors[x % 5])
    t.width( x / 100 + 1)
    t.forward(x + 20 * 6)
    t.left(59)

t.right(5)
hue = 0.0
num_shapes = 360

turtle.done
