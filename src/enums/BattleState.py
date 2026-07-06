from enum import Enum

class BattleState(Enum):
    NOT_STARTED = 0
    FINDING_VILLAGE = 1
    VILLAGE_FOUND = 2
    READING_RESOURCES = 3
    STARTED = 4
    WAITING_TO_FINISH = 5
    FINISHED = 6
    RETURNED_HOME = 7