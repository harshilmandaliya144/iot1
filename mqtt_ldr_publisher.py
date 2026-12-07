import serial
import time
import sqlite3
import paho.mqtt.publish as publish


# --------------------------------
# UART Configuration
# --------------------------------

SERIAL_PORT = "/dev/serial0"
BAUD_RATE = 9600

ser = serial.Serial(
    SERIAL_PORT,
    BAUD_RATE,
    timeout=2
)


# --------------------------------
# SQLite Database
# --------------------------------

conn = sqlite3.connect("ldr.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS ldr_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    ldr_value INTEGER
)
""")

conn.commit()


# --------------------------------
# MQTT Configuration
# --------------------------------

mqtt_host = "mqtt3.thingspeak.com"

channel_id = "3504617"

mqtt_client_id = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_username = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_password = "S8Q2Spf6DNuhTMdEx1Lf+ATw"

topic = "channels/" + channel_id + "/publish"


# --------------------------------
# Read LDR from Arduino
# --------------------------------

def get_ldr_value():

    value = ser.readline().decode("utf-8").strip()

    if value:
        return int(value)

    return None


# --------------------------------
# Main Program
# --------------------------------

record_count = 0

try:

    while True:

        # Read LDR value from Arduino
        ldr_value = get_ldr_value()

        if ldr_value is not None:

            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

            # Store in SQLite
            cursor.execute(
                """
                INSERT INTO ldr_data
                (timestamp, ldr_value)
                VALUES (?, ?)
                """,
                (timestamp, ldr_value)
            )

            conn.commit()

            record_count += 1

            print("Record:", record_count)
            print("Timestamp:", timestamp)
            print("LDR Value:", ldr_value)
            print("Stored in SQLite")

            # -----------------------------
            # Send every 5th record
            # -----------------------------

            if record_count % 5 == 0:

                payload = "field1=" + str(ldr_value)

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

        # Take one reading every 30 seconds
        time.sleep(4)


except KeyboardInterrupt:

    print("Program stopped")


finally:

    ser.close()
    conn.close()