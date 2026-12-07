import paho.mqtt.client as mqtt


mqtt_host = "mqtt3.thingspeak.com"

channel_id = "3504617"

mqtt_client_id = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_username = "PTkhMQgdJCAYFxsYMTk2JB0"
mqtt_password = "S8Q2Spf6DNuhTMdEx1Lf+ATw"


topic = "channels/" + channel_id + "/subscribe/fields/field1"


def on_connect(client, userdata, flags, rc):

    print("Connected to MQTT broker")

    client.subscribe(topic)


def on_message(client, userdata, msg):

    print("Received:", msg.payload.decode())


client = mqtt.Client()

client.username_pw_set(
    mqtt_username,
    mqtt_password
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(
    mqtt_host,
    1883,
    60
)

client.loop_forever()