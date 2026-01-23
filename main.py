# main.py
from modules.video import VideoStream
from modules.detector import Detector
from modules.counter import OccupancyCounter
from modules.mqtt_client import MQTTClient
from utils.visualizer import draw_boxes, draw_occupancy
import cv2
import time

SEND_INTERVAL = 5  # seconds
skip_frames = 5

def main():
    stream = VideoStream()
    detector = Detector()
    counter = OccupancyCounter(window_size=10)
    mqtt_client = MQTTClient()

    frame_count = 0
    boxes = []
    last_sent_time = time.time()

    print("Starting crowd monitoring. Press 'q' to quit.")

    while True:
        ret, frame = stream.read_frame()
        if not ret:
            break

        frame_count += 1

        if frame_count % skip_frames == 0:
            boxes = detector.detect_people(frame)
            counter.update(len(boxes))

        avg_occupancy = counter.get_average()
        current_count = len(boxes)
        is_empty = current_count == 0

        # Publish every SEND_INTERVAL
        if time.time() - last_sent_time >= SEND_INTERVAL:
            mqtt_client.publish(avg_occupancy, current_count, is_empty)
            last_sent_time = time.time()

        # Draw boxes and occupancy info
        draw_boxes(frame, boxes)
        frame = draw_occupancy(frame, avg_occupancy, current_count)

        cv2.imshow("Crowd Counter", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    stream.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
