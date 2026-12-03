import serial
import time
import paho.mqtt.client as mqtt

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 9600

BROKER = "localhost"
PORT = 1883
TOPIC = "asmaq/iot/room/environment"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)
client.loop_start()

print(f"[INFO] Connecting to Arduino on {SERIAL_PORT}...")
ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
time.sleep(2)

print(f"[INFO] Bridging USB Serial data to MQTT topic: {TOPIC}")
try:
    while True:
        if ser.in_waiting > 0:
            line = ser.readline().decode("utf-8", errors="ignore").strip()
            if line.startswith("{") and line.endswith("}"):
                client.publish(TOPIC, line)
                print(f"[SENT] {line}")
except KeyboardInterrupt:
    print("\n[INFO] Stopping serial bridge.")
finally:
    ser.close()
    client.loop_stop()
    client.disconnect()
