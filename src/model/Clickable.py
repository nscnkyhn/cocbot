import os
import cv2
import numpy as np
import pyautogui

class Coordinates():
    def __init__(self, xCoord, yCoord):
        self.x = xCoord
        self.y = yCoord

    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def setX(self, x):
        self.x = x

    def setY(self, y):
        self.y = y

class Clickable:
    def __init__(self, name, fileName, xCoord, yCoord, matchThreshold):
        self.name = name
        self.fileName = fileName
        self.path = f"resources/static/{self.fileName}"
        self.coordinates = Coordinates(xCoord, yCoord)
        self.matchThreshold = matchThreshold


    def locate(self):
        if not os.path.exists(self.path):
            print(f"ERROR: Resource not found: {self.name}, {self.path}")
            return False

        ssGrayscale = cv2.cvtColor(cv2.cvtColor(np.array(pyautogui.screenshot()), cv2.COLOR_RGB2BGR),
                                   cv2.COLOR_BGR2GRAY)
        lookupGrayscale = cv2.imread(self.path, cv2.IMREAD_GRAYSCALE)

        sift = cv2.SIFT_create()
        kpLookupGrayscale, descLookupGrayscale = sift.detectAndCompute(lookupGrayscale, None)
        kpSsGrayscale, descSsGrayscale = sift.detectAndCompute(ssGrayscale, None)

        if descLookupGrayscale is None or descSsGrayscale is None:
            return False

        FLANN_INDEX_KDTREE = 1
        index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
        search_params = dict(checks=50)
        flann = cv2.FlannBasedMatcher(index_params, search_params)

        matches = flann.knnMatch(descLookupGrayscale, descSsGrayscale, k=2)

        positiveMatches = []
        for m, n in matches:
            if m.distance < 0.7 * n.distance:
                positiveMatches.append(m)

        if len(positiveMatches) >= self.matchThreshold:
            src_pts = np.float32([kpLookupGrayscale[m.queryIdx].pt for m in positiveMatches]).reshape(-1, 1, 2)
            dst_pts = np.float32([kpSsGrayscale[m.trainIdx].pt for m in positiveMatches]).reshape(-1, 1, 2)

            M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)

            if M is not None:
                h, w = lookupGrayscale.shape
                pts = np.float32([[0, 0], [0, h - 1], [w - 1, h - 1], [w - 1, 0]]).reshape(-1, 1, 2)
                dst = cv2.perspectiveTransform(pts, M)
                merkez = np.mean(dst, axis=0)[0]
                print(f"{self.name} found.")
                self.coordinates.setX(merkez[0])
                self.coordinates.setY(merkez[1])
                return True

        return False

    def click(self):
        pyautogui.leftClick(self.coordinates.getX(), self.coordinates.getY())
