# modules/mqtt_client.py
import json
import paho.mqtt.client as mqtt
from config.settings import (
    MQTT_BROKER,
    MQTT_PORT,
    MQTT_CLIENT_ID,
    MQTT_TOPIC_OCCUPANCY
)

class MQTTClient:
    def __init__(self):
        self.client = mqtt.Client(
            client_id=MQTT_CLIENT_ID,
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2
        )

        
        self.client.username_pw_set("mqtt-user", "mqtt123")

        self.client.connect(MQTT_BROKER, MQTT_PORT, 60)
        self.client.loop_start()

    def publish(self, current_count, avg_count, is_empty):
        payload = {
            "current": current_count,
            "average": avg_count,
            "empty": is_empty
        }

        self.client.publish(
            MQTT_TOPIC_OCCUPANCY,
            json.dumps(payload),
            qos=0,
            retain=True
        )
