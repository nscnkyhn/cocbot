import time

from src.model.button.EveDonButton import EveDonButton
from src.model.button.SaldirButton import SaldirButton
from src.model.button.EslesmeBulButton import EslesmeBulButton
from src.model.button.SavasBaslatButton import SavasBaslatButton


if __name__ == '__main__':
    time.sleep(2)

    saldirButton = SaldirButton()
    eslesmeBulButton = EslesmeBulButton()
    savasBaslatButton = SavasBaslatButton()
    eveDonButton = EveDonButton()

    if saldirButton.locate():
        saldirButton.click()
        time.sleep(1)
        if eslesmeBulButton.locate():
            eslesmeBulButton.click()
            time.sleep(1)
            if savasBaslatButton.locate():
                savasBaslatButton.click()
                timeoutCounter = 0
                timeoutThreshold = 30
                while True:
                    if timeoutCounter >= timeoutThreshold:
                        print("Eve dönme zaman aşımına uğradı.")
                        break
                    if eveDonButton.locate():
                        eveDonButton.click()
                        break
                    else:
                        print(f"Eve dönme butonu bekleniyor. timeoutCounter: {timeoutCounter}")
                        time.sleep(10)
                    timeoutCounter += 1