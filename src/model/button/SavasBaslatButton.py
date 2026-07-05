from src.model.button.Button import Button


class SavasBaslatButton(Button):
    def __init__(self):
        self.fileName = "savasBaslat.png"
        self.name = "Savaş Başlat Button"
        self.matchThreshold = 10
        super().__init__()

