from src.model.button.Button import Button


class SaldirButton(Button):
    def __init__(self):
        self.fileName = "saldir.png"
        self.name = "Saldır Button"
        self.matchThreshold = 10
        super().__init__()
