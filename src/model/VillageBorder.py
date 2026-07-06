import cv2
import numpy as np
import pyautogui


class VillageBorder:
    def __init__(self):
        self.borderY = []
        self.borderX = []

    def detect(self):
        hsv = cv2.cvtColor(np.array(pyautogui.screenshot()), cv2.COLOR_BGR2HSV)
        lowerRedBoundary = np.array([32, 158, 182])
        upperRedBoundary = np.array([32, 167, 199])
        mask = cv2.inRange(hsv, lowerRedBoundary, upperRedBoundary)
        self.borderY, self.borderX = np.where(mask == 255)

    def getBorders(self):
        return self.borderX, self.borderY