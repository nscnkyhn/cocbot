from src.model.button.Button import Button


class EslesmeBulButton(Button):
    def __init__(self):
        self.fileName = "eslesmeBul.png"
        self.name = "Eşleşme Bul Button"
        self.matchThreshold = 10
        super().__init__()
