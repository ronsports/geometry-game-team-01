import turtle
from grid import draw_grid
screen = turtle.Screen()
screen.setup(800, 800)
screen.setworldcoordinates(
    -1, -1, 21, 21
)
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
draw_grid(pen)
screen.mainloop()