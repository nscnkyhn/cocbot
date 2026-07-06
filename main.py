import time

from src.tasks.Battle import Battle

if __name__ == '__main__':
    time.sleep(2)
    battle = Battle()

    battle.findBattle()
    battle.waitUntilVillageFound()
    battle.analyzeResources()
    battle.deployTroops()
    battle.waitUntilBattleEnds()
    battle.finishBattle()