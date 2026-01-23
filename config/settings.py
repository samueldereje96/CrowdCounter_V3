# Camera Configuration
CAMERA_URL = "http://10.249.94.77:8080/video"

# MQTT Configuration
MQTT_BROKER = "10.249.94.181" # Currently local but we will change this to the HAOS "127.0.0.1"
MQTT_PORT = 1883 # Port
MQTT_TOPIC_OCCUPANCY = "home/occupancy"
MQTT_TOPIC_HEARTBEAT = "home/heartbeat"
MQTT_CLIENT_ID = "JetsonCounter"

# Detection and Counter Settings
SKIP_FRAMES = 5          # Detect every N frames
WINDOW_SIZE = 10         # Number of frames for rolling average

# Publishing part
PUBLISH_INTERVAL = 5     # Seconds between MQTT updates

# YOLO Model Related
YOLO_MODEL = "yolov8n.pt"  # Path to your YOLOv8 model
CONFIDENCE_THRESHOLD = 0.3
