import unittest
from unittest.mock import MagicMock, call
from geometry import Point, Rectangle
from graphical_rectangle import GraphicalRectangle


class TestGraphicalRectangle(unittest.TestCase):
    def test_inheritance(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5))
        self.assertIsInstance(rectangle, Rectangle)

    def test_inherited_area(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5))
        self.assertEqual(rectangle.area(), 20)

    def test_color(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5), "red")
        self.assertEqual(rectangle.color, "red")

    def test_default_color(self):
        rectangle = GraphicalRectangle(Point(0, 0), Point(4, 5))
        self.assertEqual(rectangle.color, "blue")

    def test_draw_closed_contour(self):
        rectangle = GraphicalRectangle(Point(1, 2), Point(5, 6), "green")
        pen = MagicMock()

        rectangle.draw(pen)

        pen.pencolor.assert_called_once_with("green")
        pen.pensize.assert_called_once_with(3)
        self.assertEqual(
            pen.goto.call_args_list,
            [
                call(1, 2),
                call(5, 2),
                call(5, 6),
                call(1, 6),
                call(1, 2),
            ],
        )
