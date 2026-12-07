# import asyncio
# import RPi.GPIO as GPIO
# import time
# import aiocoap
# import aiocoap.resource as resource

# TRIG = 21
# ECHO = 20

# GPIO.setmode(GPIO.BCM)
# GPIO.setwarnings(False)

# GPIO.setup(TRIG, GPIO.OUT)
# GPIO.setup(ECHO, GPIO.IN)

# GPIO.output(TRIG, False)

# time.sleep(2)


# def get_distance():

#     # Send trigger pulse
#     GPIO.output(TRIG, True)
#     time.sleep(0.00001)
#     GPIO.output(TRIG, False)

#     # Wait for echo
#     pulse_start = time.time()

#     while GPIO.input(ECHO) == 0:
#         pulse_start = time.time()

#     # Echo received
#     pulse_end = time.time()

#     while GPIO.input(ECHO) == 1:
#         pulse_end = time.time()

#     # Calculate pulse duration
#     pulse_duration = pulse_end - pulse_start

#     # Calculate distance in cm
#     distance = pulse_duration * 34300 / 2

#     return round(distance, 2)


# class DistanceResource(resource.Resource):

#     async def render_get(self, request):

#         distance = get_distance()

#         print("Distance:", distance, "cm")

#         payload = f"distance: {distance} cm".encode("utf-8")

#         return aiocoap.Message(payload=payload)


# async def main():

#     root = resource.Site()

#     root.add_resource(
#         ['distance'],
#         DistanceResource()
#     )

#     await aiocoap.Context.create_server_context(
#         root,
#         bind=('127.0.0.1', 5683)
#     )

#     print("CoAP IoT server started")
#     print("Resource: coap://127.0.0.1:5683/distance")

#     await asyncio.get_running_loop().create_future()


# if __name__ == "__main__":

#     try:
#         asyncio.run(main())

#     finally:
#         GPIO.cleanup()


import asyncio
import RPi.GPIO as GPIO
import time
import aiocoap
import aiocoap.resource as resource

TRIG = 21
ECHO = 20

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

GPIO.output(TRIG, False)

time.sleep(2)


def get_distance():

    # Send trigger pulse
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for echo
    pulse_start = time.time()

    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()

    # Wait until echo ends
    pulse_end = time.time()

    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()

    # Calculate pulse duration
    pulse_duration = pulse_end - pulse_start

    # Calculate distance in cm
    distance = pulse_duration * 34300 / 2

    return round(distance, 2)


class DistanceResource(resource.Resource):

    async def render_get(self, request):

        distance = get_distance()

        print("Distance:", distance, "cm")

        payload = f"distance: {distance} cm".encode("utf-8")

        return aiocoap.Message(
            code=aiocoap.CONTENT,
            payload=payload
        )


async def main():

    root = resource.Site()

    root.add_resource(
        ['distance'],
        DistanceResource()
    )

    # Start CoAP server
    await aiocoap.Context.create_server_context(
        root,
        bind=('192.168.1.1', 5683)
    )

    print("CoAP IoT server started")
    print("Server IP: 192.168.1.1")
    print("Resource: coap://192.168.1.1:5683/distance")

    # Keep server running
    await asyncio.get_running_loop().create_future()


if __name__ == "__main__":

    try:
        asyncio.run(main())

    finally:
        GPIO.cleanup()