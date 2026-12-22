import network
import time
import json
from machine import ADC, Pin
from umqtt.simple import MQTTClient

# WiFi Configuration
SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

# Raspberry Pi MQTT Broker
MQTT_SERVER = "192.168.1.100"
MQTT_TOPIC = b"farmbuddy/soil"

# Soil moisture sensor
sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)

DRY_VALUE = 3000
WET_VALUE = 1400

# Connect WiFi
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

while not wifi.isconnected():
    time.sleep(1)

print("WiFi Connected")

# MQTT Connection
client = MQTTClient("FarmBuddyESP32", MQTT_SERVER)
client.connect()

while True:

    raw_value = sensor.read()

    moisture = ((DRY_VALUE - raw_value) /
                (DRY_VALUE - WET_VALUE)) * 100

    moisture = max(0, min(100, moisture))

    data = {
        "soil_moisture": round(moisture, 2),
        "raw_value": raw_value
    }

    client.publish(
        MQTT_TOPIC,
        json.dumps(data)
    )

    print(data)

    time.sleep(5)
