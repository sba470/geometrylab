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

    def test_invalid_types(self):
        values = ["hello", "", "123", None, [], {}]
        for r in values:
            with self.subTest(r=r):
                with self.assertRaises(TypeError):
                    circle.area(r)
                    
                with self.assertRaises(TypeError):
                    circle.perimeter(r)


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


    def test_invalid_types(self):
        values = ["hello", "", "123", None, [], {}]
        
        for a in values:
            with self.subTest(a=a):
                with self.assertRaises(TypeError):
                    square.area(a)
                    
                with self.assertRaises(TypeError):
                    square.perimeter(a)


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

    def test_invalid_types(self):
        values = ["hello", "", "123", None, [], {}]

        for a in values:
            for b in values:
                with self.subTest(a=a, b=b):
                    with self.assertRaises(TypeError):
                        rectangle.area(a, b)

                    with self.assertRaises(TypeError):
                        rectangle.perimeter(a, b)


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

    def test_invalid_types(self):
        values = ["hello", "", "123", None, [], {}]

        for a in values:
            with self.subTest(a=a):
                with self.assertRaises(TypeError):
                    triangle.area(a, 5)

                with self.assertRaises(TypeError):
                    triangle.area(5, a)

                with self.assertRaises(TypeError):
                    triangle.perimeter(a, 3, 4)

                with self.assertRaises(TypeError):
                    triangle.perimeter(3, a, 4)

                with self.assertRaises(TypeError):
                    triangle.perimeter(3, 4, a)


if __name__ == "__main__":
    unittest.main()
