
import unittest
import math

import circle
import square
import rectangle
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        values = [0, 1, 2, 3, 5, 0.5, 1.5, 2.5, 0.0001, 0.000001,
                  100, 1000, 1000000, -1, -5]
        for r in values:
            with self.subTest(r=r):
                res = circle.area(r)
                self.assertAlmostEqual(res, math.pi * r * r)

    def test_perimeter(self):
        values = [0, 1, 2, 3, 5, 0.5, 1.5, 2.5, 0.0001, 0.000001,
                  100, 1000, 1000000, -1, -5]
        for r in values:
            with self.subTest(r=r):
                res = circle.perimeter(r)
                self.assertAlmostEqual(res, 2 * math.pi * r)

    def test_failed_examples(self):
        with self.subTest("Площадь круга"):
            self.assertEqual(circle.area(2), 10)

        with self.subTest("Периметр круга"):
            self.assertEqual(circle.perimeter(2), 12)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        values = [0, 1, 2, 3, 5, 0.5, 1.5, 2.5, 0.0001, 0.000001,
                  100, 1000, 1000000, -1, -5]
        for a in values:
            with self.subTest(a=a):
                res = square.area(a)
                self.assertEqual(res, a * a)

    def test_perimeter(self):
        values = [0, 1, 2, 3, 5, 0.5, 1.5, 2.5, 0.0001, 0.000001,
                  100, 1000, 1000000, -1, -5]
        for a in values:
            with self.subTest(a=a):
                res = square.perimeter(a)
                self.assertEqual(res, 4 * a)

    def test_failed_examples(self):
        with self.subTest("Площадь квадрата"):
            self.assertEqual(square.area(3), 8)

        with self.subTest("Периметр квадрата"):
            self.assertEqual(square.perimeter(3), 10)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        values = [
            (0, 0), (1, 1), (2, 3), (4, 5), (10, 20),
            (0.5, 2), (1.5, 3.5), (2.5, 4.5),
            (0.0001, 0.0002), (0.000001, 5),
            (100, 200), (1000, 500), (1000000, 2000000),
            (-5, 3), (-2, -3)
        ]
        for a, b in values:
            with self.subTest(a=a, b=b):
                res = rectangle.area(a, b)
                self.assertEqual(res, a * b)

    def test_perimeter(self):
        values = [
            (0, 0), (1, 1), (2, 3), (4, 5), (10, 20),
            (0.5, 2), (1.5, 3.5), (2.5, 4.5),
            (0.0001, 0.0002), (0.000001, 5),
            (100, 200), (1000, 500), (1000000, 2000000),
            (-5, 3), (-2, -3)
        ]
        for a, b in values:
            with self.subTest(a=a, b=b):
                res = rectangle.perimeter(a, b)
                self.assertEqual(res, 2 * (a + b))

    def test_failed_examples(self):
        with self.subTest("Площадь прямоугольника"):
            self.assertEqual(rectangle.area(2, 3), 5)

        with self.subTest("Периметр прямоугольника"):
            self.assertEqual(rectangle.perimeter(2, 3), 9)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        values = [
            (0, 0), (1, 2), (2, 3), (4, 5), (10, 20),
            (0.5, 2), (1.5, 3.5), (2.5, 4.5),
            (0.0001, 0.0002), (0.000001, 5),
            (100, 200), (1000, 500), (1000000, 2000000),
            (-5, 3), (-2, -3)
        ]
        for a, h in values:
            with self.subTest(a=a, h=h):
                res = triangle.area(a, h)
                self.assertEqual(res, a * h / 2)

    def test_perimeter(self):
        values = [
            (1, 1, 1), (2, 3, 4), (3, 4, 5),
            (5, 5, 5), (10, 20, 25),
            (0.5, 1.5, 2.5), (1.5, 2.5, 3.5),
            (0.0001, 0.0002, 0.0003),
            (0.000001, 0.000002, 0.000003),
            (100, 200, 250), (1000, 2000, 2500),
            (1000000, 2000000, 2500000),
            (-1, 2, 3), (-2, -3, -4), (7, 8, 9)
        ]
        for a, b, c in values:
            with self.subTest(a=a, b=b, c=c):
                res = triangle.perimeter(a, b, c)
                self.assertEqual(res, a + b + c)

    def test_failed_examples(self):
        with self.subTest("Площадь треугольника"):
            self.assertEqual(triangle.area(4, 5), 9)

        with self.subTest("Периметр треугольника"):
            self.assertEqual(triangle.perimeter(3, 4, 5), 11)


if __name__ == "__main__":
    unittest.main()
