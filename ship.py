from cell import Cell
from enum import Enum

class Orientation(Enum):
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"

class Ship:
    def __init__(self, length: int):
        if length < 1:
            raise ValueError("invalid ship length")
        self.length = length
        self.occupied_cells: list[Cell] = []
        
    @property
    def is_placed(self):
        return len(self.occupied_cells) > 0

    @property
    def is_sunk(self):
        return self.is_placed and all(cell.attacked for cell in self.occupied_cells)
