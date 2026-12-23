from grid import Grid
from pygame import Rect
import unittest

class TestGrid(unittest.TestCase):
    def test_grid_matrix(self):
        rect = Rect(0, 0, 600, 400)
        grid = Grid(9, 7, rect)

        first_element = grid.get_cell(0, 0)
        last_element = grid.get_cell(8, 6)

        self.assertEqual(first_element.row, 0)
        self.assertEqual(last_element.col, 6)

    def test_grid_invalid_init(self):
        rect = Rect(0, 0, 600, 400)
        
        with self.assertRaises(ValueError) as ve:
            grid = Grid(-1, 7, rect)
        
        self.assertEqual(str(ve.exception), "rows_count or cols_count cannot be a negative number or 0")

    def test_invalid_area(self):
        rect = Rect(0, 0, 7, 8)

        with self.assertRaises(ValueError) as ve:
            grid = Grid(7, 9, rect)

        self.assertEqual(str(ve.exception), "area too small")
