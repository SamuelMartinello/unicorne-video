import cv2 as cv
import numpy as np
import math

import argparse

DESTINATION = "video.bin"
WIDTH = 32
HEIGHT = 24
ROTATE = False
THRESHOLD = 127

class Encode:
    __slots__ = "height", "width", "rotate", "threshold"

    def __init__(self, src: str, dst: str, width: int, height: int, rotate: bool, threshold:int):
        self.width = width
        self.height = height
        self.rotate = rotate
        self.threshold = threshold

        self.encode_video(src, dst)

    def encode_frame(self, frame: cv.typing.MatLike):
        img = cv.resize(src=frame, dsize=(self.width, self.height), interpolation=cv.INTER_AREA)
        img = cv.cvtColor(src=img, code=cv.COLOR_BGR2GRAY)
        if self.rotate:
            img = cv.rotate(src=img, rotateCode=cv.ROTATE_90_COUNTERCLOCKWISE)
        out = []
        for row in range(math.ceil(self.height / 8)):
            row_out = []
            for col in range(self.width):
                byte = 0
                for i in range(8):
                    bit = 1 if (img[8 * row + i][col] > self.threshold) else 0
                    byte += bit << i
                row_out.append(byte)
            out.append(row_out)
        return np.array(out, dtype=np.uint8)

    def encode_video(self, src: str, dst: str):
        cap = cv.VideoCapture(filename=src)
        with open(dst, 'wb') as file:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                frame_bin = self.encode_frame(frame)
                file.write(frame_bin)

def parseArguments():
    parser = argparse.ArgumentParser()

    parser.add_argument("src", type=str)

    parser.add_argument("--dst", type=str, default=DESTINATION)
    parser.add_argument("--width", type=int, default=WIDTH)
    parser.add_argument("--height", type=int, default=HEIGHT)
    parser.add_argument("--rotate", type=bool, default=ROTATE)
    parser.add_argument("--threshold", type=int, default=THRESHOLD)

    args = parser.parse_args()

    return args

def main():
    print("hi")
    args = parseArguments()

    print("You are running the script with arguments: ")
    for arg in args.__dict__:
        print(str(arg) + ": " + str(args.__dict__[arg]))

    Encode(args.src, args.dst, args.width, args.height, args.rotate, args.threshold)

if __name__ == "__main__":
    main()