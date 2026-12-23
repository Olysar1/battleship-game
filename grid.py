from cell import Cell
from pygame import Surface, Rect

class Grid:
    def __init__(self, rows_count: int, cols_count: int, area: Rect):
        if rows_count <= 0 or cols_count <= 0:
            raise ValueError("rows_count or cols_count cannot be a negative number or 0")
        if area.width <= cols_count or area.height <= rows_count:
            raise ValueError("area too small")
        self.rows_count = rows_count
        self.cols_count = cols_count
        self._cells: list[list[Cell]] = []
        self.area = area.copy()
        self.cell_size = min(self.area.width // self.cols_count, self.area.height // self.rows_count)
        self.grid_rect = Rect(0, 0, self.cell_size * self.cols_count, self.cell_size * self.rows_count)
        self.grid_rect.center = self.area.center


        for row in range(rows_count):
            self._cells.append([])
            for column in range(cols_count):
                self._cells[row].append(Cell(row, column))

    def draw(self, surface: Surface) -> "Grid":
        # STOPPED HERE
        x1 = self.grid_rect.left + self.cell_size
        #x2 = self.grid_rect.right + self.cell_size
        y1 = self.grid_rect.top
        #y2 = self.grid_rect.bottom
        
    def get_cell(self, row: int, col: int) -> Cell | None:
        if row < 0 or col < 0 or row >= self.rows_count or col >= self.cols_count:
            return None

        return self._cells[row][col]

    def get_cell_at_position(self) -> Cell | None:
        pass

