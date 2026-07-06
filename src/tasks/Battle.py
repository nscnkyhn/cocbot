import time

import numpy as np
import pyautogui

from src.enums.BattleState import BattleState
from src.model.VillageBorder import VillageBorder
from src.model.button.EslesmeBulButton import EslesmeBulButton
from src.model.button.EveDonButton import EveDonButton
from src.model.button.SaldirButton import SaldirButton
from src.model.button.SavasBaslatButton import SavasBaslatButton
from src.model.button.SavasBitirButton import SavasBitirButton
from src.model.button.YeniKoyAraButton import YeniKoyAra
from src.model.troop.Dragon import Dragon


class Battle:
    def __init__(self):
        self.battleState = BattleState.NOT_STARTED
        self.saldirButton = SaldirButton()
        self.eslesmeBulButton = EslesmeBulButton()
        self.savasBaslatButton = SavasBaslatButton()
        self.eveDonButton = EveDonButton()
        self.yeniKoyAraButton = YeniKoyAra()
        self.savasBitirButton = SavasBitirButton()

    def findBattle(self):
        time.sleep(2)
        if self.saldirButton.locate():
            self.saldirButton.click()
            time.sleep(1)
            if self.eslesmeBulButton.locate():
                self.eslesmeBulButton.click()
                time.sleep(1)
                if self.savasBaslatButton.locate():
                    self.savasBaslatButton.click()
                    self.battleState = BattleState.FINDING_VILLAGE
                else:
                    exit(f"ERROR: failed to locate {self.savasBaslatButton.name}.")
            else:
                exit(f"ERROR: failed to locate {self.eslesmeBulButton.name}.")
        else:
            exit(f"ERROR: failed to locate {self.saldirButton.name}.")

    def waitUntilVillageFound(self):
        timeoutCounterSeconds = 0
        timeoutThresholdSeconds = 30
        sleepSeconds = 2
        while timeoutCounterSeconds < timeoutThresholdSeconds:
            print(f"INFO: Waiting for village to find {timeoutCounterSeconds}/{timeoutThresholdSeconds} seconds passed.")
            timeoutCounterSeconds += sleepSeconds
            if self.yeniKoyAraButton.locate() or self.savasBitirButton.locate():
                print(f"INFO: Village found.")
                self.battleState = BattleState.VILLAGE_FOUND
                break
            time.sleep(sleepSeconds)
        if timeoutCounterSeconds >= timeoutThresholdSeconds:
            print(f"WARN: Timed out while waiting for village to find.")
            self.battleState = BattleState.NOT_STARTED

    def analyzeResources(self):
        pass

    def findNewVillage(self):
        if self.yeniKoyAraButton.locate():
            self.yeniKoyAraButton.click()
            self.battleState = BattleState.FINDING_VILLAGE
        else:
            exit(f"ERROR: failed to locate {self.yeniKoyAraButton.name}")

    def waitUntilBattleEnds(self):
        timeoutCounterSeconds = 0
        timeoutThresholdSeconds = 300
        sleepSeconds = 10
        while timeoutCounterSeconds < timeoutThresholdSeconds:
            print(f"INFO: Waiting for battle to end {timeoutCounterSeconds}/{timeoutThresholdSeconds} seconds passed.")
            timeoutCounterSeconds += sleepSeconds
            if self.eveDonButton.locate():
                print(f"INFO: Battle ended.")
                self.battleState = BattleState.FINISHED
                break
            time.sleep(sleepSeconds)
        if timeoutCounterSeconds >= timeoutThresholdSeconds:
            print(f"WARN: Timed out while waiting for battle to finish.")
            self.battleState = BattleState.NOT_STARTED

    def finishBattle(self):
        if self.eveDonButton.locate():
            self.eveDonButton.click()
            self.battleState = BattleState.RETURNED_HOME
        else:
            exit(f"ERROR: failed to locate {self.eveDonButton.name}")

    def deployTroops(self):
        global spawnableCoordX, spawnableCoordY
        self.battleState = BattleState.STARTED
        dragon = Dragon()
        if dragon.locate():
            dragon.click()

        villageBorder = VillageBorder()
        for i in range(10):
            villageBorder.detect()
            spawnableCoordX, spawnableCoordY = villageBorder.getBorders()
            if spawnableCoordX is not None and len(spawnableCoordX) > 0:
                break

        if spawnableCoordX is not None and len(spawnableCoordX) > 0:
            for i in range(13):
                rastgele_indis = np.random.randint(0, len(spawnableCoordX))
                spawn_x = int(spawnableCoordX[rastgele_indis])
                spawn_y = int(spawnableCoordY[rastgele_indis])
                pyautogui.leftClick(spawn_x, spawn_y)
                time.sleep(0.5)
        else:
            print("WARN: Ekranda asker konumlandırılabilecek kırmızı çizgi (sınır) bulunamadı!")