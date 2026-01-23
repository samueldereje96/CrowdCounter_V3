# src/video_stream.py
import cv2
from config.settings import CAMERA_URL

class VideoStream:
    def __init__(self, url=CAMERA_URL):
        self.cap = cv2.VideoCapture(url)

    def read_frame(self):
        ret, frame = self.cap.read()
        if frame is not None:
            frame = cv2.resize(frame, (640, 480))
        return ret, frame

    def release(self):
        self.cap.release()
