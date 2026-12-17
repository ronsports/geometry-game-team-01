import unittest
from unittest.mock import Mock
from geometry import Point
from graphical_point import GraphicalPoint
from graphical_rectangle import GraphicalRectangle


class TestPolymorphism(unittest.TestCase):
    def test_draw_different_objects(self):
        rectangle = GraphicalRectangle(Point(2, 2), Point(8, 6), "blue")
        point = GraphicalPoint(4, 5, "green")
        objects = [rectangle, point]
        pen = Mock()

        for obj in objects:
            obj.draw(pen)

        pen.pencolor.assert_any_call("blue")
        pen.dot.assert_called_once_with(10, "green")