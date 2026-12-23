class Cell:
    def __init__(self, row: int, col: int, ship: "Ship | None" = None):
        self.row = row
        self.col = col
        self.ship = ship
        self.attacked = False

    @property
    def has_been_attacked(self):
        return self.attacked

    @property
    def has_ship(self):
        return self.ship is not None
    
    def receive_attack(self) -> bool:
        if not self.attacked:
            self.attacked = True
            return True
        return False
