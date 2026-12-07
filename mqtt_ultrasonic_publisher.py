import RPi.GPIO as GPIO
import time
import sqlite3
import paho.mqtt.publish as publish


# -----------------------------
# Ultrasonic Sensor
# -----------------------------
TRIG = 21
ECHO = 20

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG, False)

time.sleep(2)


# -----------------------------
# SQLite Database
# -----------------------------
conn = sqlite3.connect("distance.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS distance_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    distance REAL
)
""")

conn.commit()


# -----------------------------
# MQTT Configuration
# -----------------------------
mqtt_host = "mqtt3.thingspeak.com"

channel_id = "3504617"

mqtt_client_id = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_username = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_password = "S8Q2Spf6DNuhTMdEx1Lf+ATw"

topic = "channels/" + channel_id + "/publish"


# -----------------------------
# Get Distance
# -----------------------------
def get_distance():

    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    pulse_start = time.time()

    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    pulse_end = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start

    distance = pulse_duration * 34300 / 2

    return round(distance, 2)


# -----------------------------
# Main Program
# -----------------------------
record_count = 0

try:

    while True:

        # Get ultrasonic distance
        distance = get_distance()

        # Current timestamp
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

        # Store in SQLite
        cursor.execute(
            "INSERT INTO distance_data (timestamp, distance) VALUES (?, ?)",
            (timestamp, distance)
        )

        conn.commit()

        record_count += 1

        print("Record:", record_count)
        print("Timestamp:", timestamp)
        print("Distance:", distance, "cm")
        print("Stored in SQLite")

        # -----------------------------
        # Send every 5th record
        # -----------------------------
        if record_count % 5 == 0:

            payload = "field1=" + str(distance)

            publish.single(
                topic,
                payload,
                hostname=mqtt_host,
                port=1883,
                client_id=mqtt_client_id,
                auth={
                    "username": mqtt_username,
                    "password": mqtt_password
                }
            )

            print("5th record sent through MQTT")
            print("Published:", payload)

        print("----------------------------")

        # Wait 30 seconds
        time.sleep(30)


except KeyboardInterrupt:

    print("Program stopped")


finally:

    GPIO.cleanup()
    conn.close()