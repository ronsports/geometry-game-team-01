import unittest
from unittest.mock import Mock
from geometry import Point
from graphical_point import GraphicalPoint


class TestGraphicalPoint(unittest.TestCase):
    def test_inheritance(self):
        point = GraphicalPoint(3, 4)
        self.assertIsInstance(point, Point)

    def test_inherited_coordinates(self):
        point = GraphicalPoint(3, 4)
        self.assertEqual(point.x, 3)
        self.assertEqual(point.y, 4)

    def test_inherited_distance(self):
        point = GraphicalPoint(3, 4)
        self.assertAlmostEqual(point.distance(0, 0), 5)

    def test_color(self):
        point = GraphicalPoint(3, 4, "red")
        self.assertEqual(point.color, "red")

    def test_inside_rectangle(self):
        point = GraphicalPoint(5, 5)
        self.assertTrue(point.falls_in_rectangle((2, 2), (8, 8)))

    def test_distance_from_point(self):
        point1 = GraphicalPoint(3, 4)
        point2 = Point(0, 0)
        self.assertAlmostEqual(point1.distance_from_point(point2), 5)

    def test_draw(self):
        point = GraphicalPoint(3, 4, "green")
        pen = Mock()
        point.draw(pen)
        pen.goto.assert_called_once_with(3, 4)
        pen.dot.assert_called_once_with(10, "green")