import turtle
from graphical_point import GraphicalPoint

screen = turtle.Screen()
screen.setup(800, 800)
screen.setworldcoordinates(-1, -1, 21, 21)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

point1 = GraphicalPoint(3, 4, "green")
point2 = GraphicalPoint(8, 6, "red")
point3 = GraphicalPoint(12, 15, "blue")

point1.draw(pen)
point2.draw(pen)
point3.draw(pen)

screen.mainloop()
