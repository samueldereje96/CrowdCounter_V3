# utils/visualizer.py
import cv2

def draw_boxes(frame, boxes):
    """
    Draw bounding boxes and confidence on the frame.
    """
    for x1, y1, x2, y2, conf in boxes:
        # Rounded rectangle
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f"{conf:.2f}", (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

def draw_occupancy(frame, avg_occupancy, current_count):
    """
    Draw occupancy information on the frame.
    """
    cv2.putText(frame, f"Current Count: {current_count}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(frame, f"Average Count: {avg_occupancy:.1f}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 200, 255), 2)
    return frame
