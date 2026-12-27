from cell import Cell
from ship import Ship, Orientation
from pygame import Surface, Rect, draw
from setup import BOARD_BORDER, GRID_COLOR, BOARD_BG, BOARD_BORDER_RADIUS, BOARD_BORDER_WIDTH, GRID_LINE_WIDTH, HOVER_COLOR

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

    def draw(self, surface: Surface, hovered_cell: Cell | None = None) -> None:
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
        
        if hovered_cell != None:
            hovered_cell_rect = self.get_cell_rect(hovered_cell)
            cell_btlr = BOARD_BORDER_RADIUS if self.grid_rect.topleft == hovered_cell_rect.topleft else 0
            cell_bblr = BOARD_BORDER_RADIUS if self.grid_rect.bottomleft == hovered_cell_rect.bottomleft else 0
            cell_btrr = BOARD_BORDER_RADIUS if self.grid_rect.topright == hovered_cell_rect.topright else 0
            cell_bbrr = BOARD_BORDER_RADIUS if self.grid_rect.bottomright == hovered_cell_rect.bottomright else 0

            draw.rect(surface, HOVER_COLOR, hovered_cell_rect, border_top_left_radius = cell_btlr, border_bottom_left_radius = cell_bblr, border_top_right_radius = cell_btrr, border_bottom_right_radius = cell_bbrr)
        
        draw.rect(surface, BOARD_BORDER, self.grid_rect, width = BOARD_BORDER_WIDTH, border_radius = BOARD_BORDER_RADIUS) 
        
    def get_cell(self, row: int, col: int) -> Cell | None:
        if row < 0 or col < 0 or row >= self.rows_count or col >= self.cols_count:
            return None

        return self._cells[row][col]

    def get_cell_at_position(self, pos: tuple[int, int]) -> Cell | None:
        row = (pos[1] - self.grid_rect.top) // self.cell_size
        col = (pos[0] - self.grid_rect.left) // self.cell_size

        return self.get_cell(row, col)

    def get_cell_rect(self, cell: Cell) -> Rect:
        x = self.grid_rect.left + cell.col * self.cell_size
        y = self.grid_rect.top + cell.row * self.cell_size

        return Rect(x, y, self.cell_size, self.cell_size)

    def place_ship(self, ship: Ship, starting_cell: Cell, orientation: Orientation) -> bool:
        starting_row = starting_cell.row
        starting_col = starting_cell.col
        own_starting_cell = self.get_cell(starting_row, starting_col)
        
        if not isinstance(orientation, Orientation):
            raise ValueError("invalid orientation")
        if ship.is_placed:
            return False
        if own_starting_cell is None or own_starting_cell is not starting_cell:
            return False
        if (orientation == Orientation.HORIZONTAL and starting_col + ship.length > self.cols_count) or (orientation == Orientation.VERTICAL and starting_row + ship.length > self.rows_count):
            return False

        cells = []
        
        for n in range(ship.length):
            measured_row = starting_row + n if orientation == Orientation.VERTICAL else starting_row
            measured_col = starting_col + n if orientation == Orientation.HORIZONTAL else starting_col

            cell = self.get_cell(measured_row, measured_col)
            
            if cell.has_ship:
                return False

            cells.append(cell)
        
        for c in cells:
            c.ship = ship

        ship.occupied_cells = cells

        return True
