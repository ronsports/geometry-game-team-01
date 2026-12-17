import turtle
from geometry import Point
from graphical_point import GraphicalPoint
from graphical_rectangle import GraphicalRectangle
from grid import draw_grid


class RectangleGameUI:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Geometry Game")
        self.screen.setup(width=800, height=800)
        self.screen.setworldcoordinates(-1, -1, 21, 21)

        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.penup()

        self.rectangle = GraphicalRectangle(
            Point(3, 3),
            Point(15, 12),
            "blue"
        )
        self.points = [
            GraphicalPoint(8, 9),
            GraphicalPoint(18, 8),
            GraphicalPoint(3, 7),
            GraphicalPoint(15, 12),
            GraphicalPoint(10, 5)
        ]

    def update_colors(self):
        lowleft = (self.rectangle.lowleft.x, self.rectangle.lowleft.y)
        upright = (self.rectangle.upright.x, self.rectangle.upright.y)

        for point in self.points:
            if point.falls_in_rectangle(lowleft, upright):
                point.color = "green"
            else:
                point.color = "red"

    def draw(self):
        draw_grid(self.pen)
        self.update_colors()
        objects = [self.rectangle] + self.points
        for obj in objects:
            obj.draw(self.pen)

    def run(self):
        self.draw()
        self.screen.mainloop()