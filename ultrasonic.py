
import RPi.GPIO as GPIO
import time
import sqlite3
from datetime import datetime

# GPIO Configuration
TRIG = 23
ECHO = 24

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

# Database Connection
conn = sqlite3.connect("ultrasonic.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS ultrasonic_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    distance REAL
)
""")

conn.commit()

try:
    while True:

        # Send ultrasonic pulse
        GPIO.output(TRIG, True)
        time.sleep(0.00001)
        GPIO.output(TRIG, False)

        # Calculate distance
        while GPIO.input(ECHO) == 0:
            pulse_start = time.time()

        while GPIO.input(ECHO) == 1:
            pulse_end = time.time()

        duration = pulse_end - pulse_start

        distance = duration * 17150
        distance = round(distance, 2)

        # Current Date and Time
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Insert into Database
        cursor.execute(
            "INSERT INTO ultrasonic_data (timestamp, distance) VALUES (?, ?)",
            (timestamp, distance)
        )

        conn.commit()

        print("Time:", timestamp)
        print("Distance:", distance, "cm")

        time.sleep(2)

except KeyboardInterrupt:
    print("Program stopped")

finally:
    GPIO.cleanup()
    conn.close()
