import paho.mqtt.client as mqtt
import json

def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to Farm Buddy")
    client.subscribe("farmbuddy/soil")

def on_message(client, userdata, message):

    data = json.loads(message.payload.decode())

    moisture = data["soil_moisture"]

    print("Soil Moisture:", moisture, "%")

    if moisture < 30:
        print("Alert: Soil moisture is low")

    elif moisture > 80:
        print("Soil moisture is high")

    else:
        print("Soil moisture is within configured range")

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)

client.loop_forever()
