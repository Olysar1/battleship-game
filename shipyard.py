from pygame import Rect, Surface, draw
from ship import Ship
from orientation import Orientation
from setup import SHIPYARD_BG, PANEL_BORDER, SHIPYARD_BORDER_RADIUS, SHIPYARD_BORDER_WIDTH, SHIPYARD_LINE_WIDTH

class Shipyard:
    def __init__(self, ships: list[Ship], cell_size, area: Rect):
        self.area = area.copy()
        self.cell_size: int = cell_size
        self._available_ships: list[Ship] = list(ships)
        self._dragged_ship: Ship | None = None
        self._drag_orientation: Orientation | None = None

    def get_ship_rects(ship: Ship) -> list[Rect]:
        rects = []

        for cell in ship.occupied_cells:
            #NEEDS ADJUST. TEMP!!!
            rects.append(Rect(30, 500, self.cell_size, self.cell_size))

        return rects

    def draw(self, surface: Surface) -> None:
        draw.rect(surface, SHIPYARD_BG, self.area, border_radius = SHIPYARD_BORDER_RADIUS)

        draw.rect(surface, PANEL_BORDER, self.area, border_radius = SHIPYARD_BORDER_RADIUS, width = SHIPYARD_BORDER_WIDTH)
        draw.line(surface, PANEL_BORDER, (self.area.midleft[0] + 10, self.area.midleft[1]), (self.area.midright[0] - 10, self.area.midright[1]), SHIPYARD_LINE_WIDTH)
