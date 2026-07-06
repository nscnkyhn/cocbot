from src.model.button.Button import Button


class SavasBitirButton(Button):
    def __init__(self):
        self.fileName = "savasBitir.png"
        self.name = "Savaş Bitir Button"
        self.matchThreshold = 10
        super().__init__()

