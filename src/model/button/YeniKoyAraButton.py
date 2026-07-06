from src.model.button.Button import Button


class YeniKoyAra(Button):
    def __init__(self):
        self.fileName = "yeniKoyAra.png"
        self.name = "Yeni Köy Ara Button"
        self.matchThreshold = 10
        super().__init__()

