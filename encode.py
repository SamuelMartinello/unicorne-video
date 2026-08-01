import cv2 as cv
import numpy as np
import math

WIDTH = 40
HEIGHT = 32

class Encode:
    __slots__ = "height", "width"

    def __init__(self, src: str, dst: str = 'video.bin', width: int = WIDTH, height: int = HEIGHT, rotate: bool = False, threshold: int = 127):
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
        for byte in range(math.ceil(self.height / 8)):
            row = []
            for col in range(self.width):
                byte = 0
                for i in range(8):
                    bit = 1 if (img[8 * byte + i][col] > self.threshold) else 0
                    byte += bit << i
                row.append(byte)
            out.append(row)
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