from cell import Cell
import unittest

class TestCell(unittest.TestCase):
   def test_cell_has_ship(self):
        cell = Cell(1, 2)

        self.assertEqual(cell.has_ship, False)

   def test_cell_attack(self):
        cell = Cell(1, 2)

        self.assertEqual(cell.attacked, False)
        cell.receive_attack()
        self.assertEqual(cell.attacked, True)
