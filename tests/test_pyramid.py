import unittest

from try_star.pyramid import render_pyramid


class PyramidTests(unittest.TestCase):
    def test_single_row(self):
        self.assertEqual(render_pyramid(1), "*")

    def test_rows_are_centered_without_trailing_whitespace(self):
        self.assertEqual(render_pyramid(3), "  *\n ***\n*****")

    def test_maximum_height(self):
        rows = render_pyramid(100).splitlines()
        self.assertEqual(len(rows), 100)
        self.assertEqual(rows[-1], "*" * 199)

    def test_out_of_range(self):
        for height in (-1, 0, 101):
            with self.subTest(height=height), self.assertRaises(ValueError):
                render_pyramid(height)
