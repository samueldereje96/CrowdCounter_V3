# CrowdCounter V3

Watch a camera feed and publish room occupancy to an MQTT broker. The OpenCV window draws a box around each person, labels the detection confidence, and shows the latest count alongside a rolling average.

![YOLOv8 detection boxes around four pedestrians with current and average counts overlaid](docs/images/occupancy.png)

The detector found four people in the [Ultralytics bus sample](https://github.com/ultralytics/ultralytics/blob/main/ultralytics/assets/bus.jpg). The first reading sets both the current count and the rolling average to four.

## Run locally

Use Python 3.11, a desktop with a display, a camera or video file, and a reachable MQTT broker. Run the commands from the repository root.

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS or Linux.

```sh
python -m pip install ultralytics opencv-python "paho-mqtt>=2,<3"
```

1. In [config/settings.py](config/settings.py), set `CAMERA_URL` to a stream URL, a video path, or the integer `0` for the default webcam. Set `MQTT_BROKER`, `MQTT_PORT`, `MQTT_CLIENT_ID` and `MQTT_TOPIC_OCCUPANCY` for your broker.
2. In [modules/mqtt_client.py](modules/mqtt_client.py), replace the sample credentials locally with credentials for your broker. Keep secrets out of Git.
3. Place `yolov8n.pt` in the repository root or allow Ultralytics to download it on first use.
4. Run `python main.py`. Press **q** in the video window to quit.

## Check the count

[The detector](modules/detector.py) keeps COCO person detections at confidence 0.3 or higher. [The main loop](main.py) runs detection every fifth frame and reuses the most recent boxes between detections. The [counter](modules/counter.py) averages the last ten detection results. Each result counts visible people in one frame.

Try a clip where someone enters and leaves the scene. The current count should fall to zero before the rolling average settles. If the window closes immediately, check whether OpenCV can read the configured source.

## MQTT messages

Subscribe to the configured occupancy topic. The client publishes about every five seconds with QoS 0 and retains the latest message for new subscribers.

**Field mapping in this version.** The main loop passes the average first, while the publisher expects the current count first. For a latest count of 2 and a rolling average of 1.4, subscribers receive

```json
{"current": 1.4, "average": 2, "empty": false}
```

Read `current` as the rolling average and `average` as the latest count. `empty` is true when the latest count is zero. The on-screen labels follow their usual meanings.

For a local history dashboard and webhook integration, see [CrowdCounter V2](https://github.com/samueldereje96/CrowdCounter_V2).
