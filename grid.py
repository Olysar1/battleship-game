from cell import Cell
from pygame import Surface, Rect, draw
from setup import BOARD_BORDER, GRID_COLOR, BOARD_BG, BOARD_BORDER_RADIUS, BOARD_BORDER_WIDTH, GRID_LINE_WIDTH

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
        self.grid_rect = Rect(self.area.left, self.area.top, self.cell_size * self.cols_count, self.cell_size * self.rows_count)
        self.grid_rect.center = self.area.center


        for row in range(rows_count):
            self._cells.append([])
            for column in range(cols_count):
                self._cells[row].append(Cell(row, column))

    def draw(self, surface: Surface) -> None:
        draw.rect(surface, BOARD_BG, self.grid_rect, border_radius = BOARD_BORDER_RADIUS)
        
        for row_line in range(1, self.rows_count):
            y_offset = self.cell_size * row_line + self.grid_rect.top
            start_pos = (self.grid_rect.left, y_offset)
            end_pos = (self.grid_rect.right - 1, y_offset)
            draw.line(surface, GRID_COLOR, start_pos, end_pos, GRID_LINE_WIDTH)
        
        for col_line in range(1, self.cols_count):
            x_offset = self.cell_size * col_line + self.grid_rect.left
            start_pos = (x_offset, self.grid_rect.top)
            end_pos = (x_offset, self.grid_rect.bottom - 1)
            draw.line(surface, GRID_COLOR, start_pos, end_pos, GRID_LINE_WIDTH)

        draw.rect(surface, BOARD_BORDER, self.grid_rect, width = BOARD_BORDER_WIDTH, border_radius = BOARD_BORDER_RADIUS) 
        
    def get_cell(self, row: int, col: int) -> Cell | None:
        if row < 0 or col < 0 or row >= self.rows_count or col >= self.cols_count:
            return None

        return self._cells[row][col]

    def get_cell_at_position(self) -> Cell | None:
        pass

