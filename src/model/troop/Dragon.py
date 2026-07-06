from src.model.troop.Troop import Troop


class Dragon(Troop):
    def __init__(self):
        self.fileName = "dragon.png"
        self.name = "Dragon Troop Icon"
        self.matchThreshold = 10
        super().__init__()