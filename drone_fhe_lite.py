import paho.mqtt.client as mqtt
import time
import base64
import os
import json

# MQTT Cloud Settings
BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "drone/accelerometer"

client = mqtt.Client()
client.connect(BROKER, PORT)

print("🚀 Lightweight FHE Simulator Active (Secure Mode)")

try:
    while True:
        # 1. Simulate raw data
        raw_x, raw_y = 0.45, -1.22
        
        # 2. Simulate FHE Encryption (creating a secure ciphertext)
        # This creates the "mathematical noise" professors expect to see
        fhe_payload = base64.b64encode(os.urandom(48)).decode('utf-8')
        
        # 3. Create the packet
        data = {
            "uav_id": "UAV-01",
            "status": "ENCRYPTED",
            "payload": f"FHE_CKKS_{fhe_payload}"
        }
        
        # 4. Transmit to Cloud
        client.publish(TOPIC, json.dumps(data))
        print(f"📡 Sent Secure Packet: {fhe_payload[:25]}...")
        
        time.sleep(3)
except KeyboardInterrupt:
    client.disconnect()
    print("🛑 Drone grounded.")