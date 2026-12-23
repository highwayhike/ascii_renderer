import numpy as np
import cv2 as cv
import os 
import time 
import sys

from core.converter import Converter
from core.renderer import Renderer

ASCII_CHARSET = "@%#*+=-:. "

WINDOW_NAME = 'ASCII_STREAM'
WIDTH = 120
HEIGHT = 40

def main():

    converter = Converter(ASCII_CHARSET, WIDTH, HEIGHT)
    renderer = Renderer()
    
    renderer.hide_cursor()


    cap = cv.VideoCapture(0)
    
    if not cap.isOpened():
        print("[ERROR]: Couldn't open camera. Maybe webcam isn't on? Aborting...")
        exit(-1)

    try:
        while True:

            ret, frame = cap.read()
 
            if not ret:
                print("[ERROR]: Can't receive frame. Maybe stream ended?")
                break

            if frame is None:
                print("[ERROR]: Couldn't read frame...")
                break

            frame =cv.flip(frame, 1)
            ascii_frame = converter.convert(frame)

            renderer.render(ascii_frame)

            time.sleep(0.03)
    

    except KeyboardInterrupt:
        pass

    finally:
        cap.release()
        cv.destroyAllWindows()

if __name__ == "__main__":
       main()
