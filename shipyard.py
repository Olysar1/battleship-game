from pygame import Rect
from ship import Ship
from orientation import Orientation

class Shipyard:
    def __init__(self, area: Rect, ships: list[Ship]):
        self.area = area.copy()
        self._available_ships = list(ships)
        self._dragged_ship: Ship | None = None
        self._drag_orientation: Orientation | None = None

    def draw(self, surface: Surface) -> None:
        pass
