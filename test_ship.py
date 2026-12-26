from ship import Ship
import unittest

class TestShip(unittest.TestCase):
    def test_ship_init_3(self):
        ship = Ship(3)

        self.assertEqual(ship.length, 3)
        self.assertEqual(ship.occupied_cells, [])
        self.assertEqual(ship.is_placed, False)
        self.assertEqual(ship.is_sunk, False)

    def test_ship_init_5(self):
        ship = Ship(3)

        self.assertEqual(ship.length, 3)
        self.assertEqual(ship.occupied_cells, [])
        self.assertEqual(ship.is_placed, False)
        self.assertEqual(ship.is_sunk, False)

    def test_ship_invalid_init(self):
        with self.assertRaises(ValueError) as ve:
            ship = Ship(-1)
        
        self.assertEqual(str(ve.exception), "invalid ship length")
