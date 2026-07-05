from src.model.button.Button import Button


class EveDonButton(Button):
    def __init__(self):
        self.fileName = "eveDon.png"
        self.name = "Eve Dön Button"
        self.matchThreshold = 10
        super().__init__()

