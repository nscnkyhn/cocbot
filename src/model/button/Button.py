from src.model.Clickable import Clickable

class Button(Clickable):
    def __init__(self):
        super().__init__(self.name, self.fileName, -1, -1, self.matchThreshold)