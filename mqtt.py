from __future__ import print_function
import paho.mqtt.publish as publish
import time
import RPi.GPIO as GPIO

channel_id = "3504617"
mqtt_host = "mqtt3.thingspeak.com"

mqtt_client_id = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_username = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_password = "S8Q2Spf6DNuhTMdEx1Lf+ATw"

topic = "channels/"+channel_id+"/publish"

TRIG = 21
ECHO = 20

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(TRIG,GPIO.OUT)
GPIO.setup(ECHO,GPIO.IN)

GPIO.output(TRIG,False)


time.sleep(2)

def get_distance():
    GPIO.output(TRIG,True)
    time.sleep(0.00001)
    GPIO.output(TRIG,False)
    
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()
        
    pulse_duration = pulse_end - pulse_start
    
    distance = pulse_duration * 34300/2
    print("distance: ",distance)

    return round(distance,2)

try:
    while True:
        distance = get_distance()
        print("Distance: ",distance,"cm")
        payload = "field1="+str(distance)
        try:
            print("publishing: ",payload)
            publish.single(topic,payload,hostname=mqtt_host,port=80,transport="websockets",client_id=mqtt_client_id,auth={'username':mqtt_username,'password':mqtt_password})
            print("data published successfully")
            
        except Exception as ex:
            print("MQTT Error: ",ex)
            
        time.sleep(3)
except KeyboardInterrupt:
    print("program stopped")
    
finally:
    GPIO.cleanup()









