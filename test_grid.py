from grid import Grid
from ship import Ship, Orientation
from pygame import Rect
import unittest

class TestGrid(unittest.TestCase):
    def test_grid_matrix(self):
        rect = Rect(30, 90, 450, 350)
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

    def test_place_ship(self):
        rect = Rect(30, 90, 450, 350)
        grid = Grid(9, 7, rect)
        starting_cell = grid.get_cell(2, 3)
        ship = Ship(4)

        placement_result = grid.place_ship(ship, starting_cell, Orientation.HORIZONTAL)
        self.assertEqual(placement_result, True)

        last_cell = grid.get_cell(2, 6)

        self.assertEqual(last_cell.ship, ship)

    def test_place_ship_vertical(self):
        rect = Rect(30, 90, 450, 350)
        grid = Grid(9, 7, rect)
        starting_cell = grid.get_cell(2, 3)
        ship = Ship(4)

        placement_result = grid.place_ship(ship, starting_cell, Orientation.VERTICAL)
        self.assertEqual(placement_result, True)

        last_cell = grid.get_cell(5, 3)

        self.assertEqual(last_cell.ship, ship)

    def test_place_ship_overlap(self):
        FAILED_SHIP_LENGTH = 3
        FAILED_SHIP_STARTING_ROW = 2
        FAILED_SHIP_ORIENTATION = Orientation.VERTICAL
        rect = Rect(30, 90, 450, 350)
        grid = Grid(9, 7, rect)
        starting_cell1 = grid.get_cell(3, 3)
        starting_cell2 = grid.get_cell(FAILED_SHIP_STARTING_ROW, 4)
        ship1 = Ship(4)
        ship2 = Ship(FAILED_SHIP_LENGTH)

        placement_result1 = grid.place_ship(ship1, starting_cell1, Orientation.HORIZONTAL)
        placement_result2 = grid.place_ship(ship2, starting_cell2, FAILED_SHIP_ORIENTATION)
        
        self.assertEqual(placement_result2, False)
        self.assertEqual(ship1.is_placed, True)
        self.assertEqual(ship2.is_placed, False)

        for n in range(FAILED_SHIP_LENGTH):
            cell = grid.get_cell(FAILED_SHIP_STARTING_ROW + n, 4)
            
            self.assertEqual(cell.has_ship == False or cell.ship is not ship2, True)

    def test_place_ship_invalid_orientation(self):
        rect = Rect(30, 90, 450, 350)
        grid = Grid(9, 7, rect)
        starting_cell = grid.get_cell(2, 3)
        ship = Ship(4)

        with self.assertRaises(ValueError) as ve:
            grid.place_ship(ship, starting_cell, "invalid_orientation")

        self.assertEqual(str(ve.exception), "invalid orientation")
