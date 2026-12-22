import numpy as np
import cv2 as cv
import os 
from screeninfo import get_monitors

ASCII_CHARSET = '1234567890!@#$%^&*()`~_+-=qwertyuiopQWERTYUIOP[]{}asdfghjklASDFGHJKL;\'\:"zxcvbnmZXCVBNM,./<>?'
WINDOW_NAME = 'ASCII_STREAM'

WIDTH = 1000
HEIGHT = 1000

def main():

    cap = cv.VideoCapture(0)

    cv.namedWindow(WINDOW_NAME, cv.WINDOW_NORMAL)
    cv.resizeWindow(WINDOW_NAME, WIDTH, HEIGHT)

    if not cap.isOpened():
        print("[ERROR]: Couldn't open camera. Maybe webcam isn't on? Aborting...")
        exit(-1)

    while True:

        ret, frame = cap.read()
 
        if not ret:
            print("[ERROR]: Can't receive frame. Maybe stream ended?")
            break

        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        cv.imshow(WINDOW_NAME, gray)

        if cv.waitKey(1) == ord('q'):
            break
 
    cap.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()
