# src/detector.py
from ultralytics import YOLO
import cv2

class Detector:
    def __init__(self, model_path="yolov8n.pt", conf_threshold=0.3):
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold

    def detect_people(self, frame):
        """
        Detect people in a frame.
        Returns a list of bounding boxes: (x1, y1, x2, y2, conf)
        """
        results = self.model(frame)[0]
        boxes = []
        for r in results.boxes:
            if int(r.cls[0]) == 0:  # COCO class 0 = person
                conf = float(r.conf[0])
                if conf >= self.conf_threshold:
                    x1, y1, x2, y2 = map(int, r.xyxy[0])
                    boxes.append((x1, y1, x2, y2, conf))
        return boxes
