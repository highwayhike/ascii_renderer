
import numpy as np
import cv2 as cv

class Converter:

    def __init__(self, charset, width, height):
        
        self.charset = charset
        self.width = width
        self.height = height

    def convert(self, frame):

        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        gray = cv.resize(
                gray,
                (self.width, self.height),
                interpolation = cv.INTER_AREA
        )

        gray = cv.normalize(
            gray,
            None,
            0,
            255,
            cv.NORM_MINMAX
        )


        indices = (
                gray.astype(np.uint16) * 
                (len(self.charset) - 1) // 255
        )
        
        results = []

        for index, row in enumerate(indices):
            line = []
            for x, i in enumerate(row):
                char = self.charset[i]
                contrast = int(gray[index, x])
                line.append((char, contrast))
            
            results.append(line)

        return results
