import numpy as np
import cv2 as cv
import os 
import time 


ASCII_CHARSET = "1234567890!@#$%^&*()`~_+-=qwertyuiopQWERTYUIOP[]{}asdfghjklASDFGHJKL;':\"zxcvbnmZXCVBNM,./<>?"

#ASCII_CHARSET = " .'`^\",:;Il!i~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
WINDOW_NAME = 'ASCII_STREAM'

WIDTH = 120
HEIGHT = 40

def to_ascii(frame):
    
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    
    gray = cv.resize(
            gray,
            (WIDTH, HEIGHT),
            interpolation = cv.INTER_AREA
    )


    # Normalize to avoid overflow
    gray = cv.normalize(
            gray,
            None,
            0,
            255,
            cv.NORM_MINMAX
    )

    indices = (
            gray.astype(np.uint16) * 
            (len(ASCII_CHARSET) - 1) // 255
    )

    results = []

    for row in indices:
        line = ''.join(ASCII_CHARSET[i] for i in row)
        results.append(line)

    return '\n'.join(results)


def main():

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

            frame = cv.flip(frame, 1)
            ascii_frame = to_ascii(frame)

            print("\033[H" + ascii_frame, end="", flush=True)
            time.sleep(0.03)
    

    except KeyboardInterrupt:
        pass

    finally:
        cap.release()
        cv.destroyAllWindows()

if __name__ == "__main__":
    main()
