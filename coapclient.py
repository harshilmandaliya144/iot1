    
# import asyncio
# import aiocoap


# async def main():

#     protocol = await aiocoap.Context.create_client_context()

#     while True:

#         request = aiocoap.Message(
#             code=aiocoap.GET,
#             uri='coap://127.0.0.1:5683/distance'
#         )

#         try:

#             response = await protocol.request(request).response

#             print(f"Response code: {response.code}")
#             print(f"Server payload: {response.payload.decode('utf-8')}")
#             print("-------------------------")

#         except Exception as ex:

#             print(f"Failed to fetch resource: {ex}")

#         # Wait 1 second before next request
#         await asyncio.sleep(1)


# if __name__ == "__main__":
#     try:
#         asyncio.run(main())

#     except KeyboardInterrupt:
#         print("\nClient stopped")


import asyncio
import aiocoap


async def main():

    protocol = await aiocoap.Context.create_client_context()

    while True:

        request = aiocoap.Message(
            code=aiocoap.GET,
            uri='coap://192.168.1.1:5683/distance'
        )

        try:

            response = await protocol.request(request).response

            print("Response code:", response.code)
            print("Server payload:",
                  response.payload.decode('utf-8'))

            print("-------------------------")

        except Exception as ex:

            print("Failed to fetch resource:", ex)

        # Wait 20 seconds before next request
        await asyncio.sleep(20)


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nClient stopped")