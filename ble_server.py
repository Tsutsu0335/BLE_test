import asyncio
import sys
from typing import Any

from bless import (
    BlessServer,
    BlessGATTCharacteristic,
    GATTCharacteristicProperties,
    GATTAttributePermissions,
)


# ============================================================
# BLE settings
# ============================================================

DEVICE_NAME = "MyBLE-PC"

SERVICE_UUID = (
    "A07498CA-AD5B-474E-940D-16F1FBE7E8CD"
)

CHARACTERISTIC_UUID = (
    "51FF12BB-3ED8-46E5-B4F9-D64E2FEC021B"
)

CHARACTERISTIC_VALUE = bytearray(
    b"Hello Android!"
)


# ============================================================
# READ callback
# ============================================================

def read_request(
    characteristic: BlessGATTCharacteristic,
    **kwargs: Any
) -> bytearray:

    print("Read request received")

    print(
        f"Returning: {characteristic.value}"
    )

    return characteristic.value


# ============================================================
# WRITE callback
# ============================================================

def write_request(
    characteristic: BlessGATTCharacteristic,
    value: Any,
    **kwargs: Any
):

    # BLEから受信したデータ
    data = bytes(value)

    # UTF-8として文字列に変換
    try:

        text = data.decode("utf-8")

    except UnicodeDecodeError:

        text = repr(data)


    print()
    print("================================")
    print("Write request received")
    print(f"Received bytes: {data}")
    print(f"Received text : {text}")
    print("================================")
    print()


# ============================================================
# BLE server
# ============================================================

async def run_ble_server(
    loop: asyncio.AbstractEventLoop
):

    # --------------------------------------------------------
    # Create Server
    # --------------------------------------------------------

    server = BlessServer(
        name=DEVICE_NAME,
        loop=loop
    )


    # --------------------------------------------------------
    # Register callbacks
    # --------------------------------------------------------

    server.read_request_func = read_request

    server.write_request_func = write_request


    # --------------------------------------------------------
    # Add Service
    # --------------------------------------------------------

    await server.add_new_service(
        SERVICE_UUID
    )


    # --------------------------------------------------------
    # Add Characteristic
    # --------------------------------------------------------

    await server.add_new_characteristic(
        SERVICE_UUID,
        CHARACTERISTIC_UUID,

        # READ + WRITE
        GATTCharacteristicProperties.read
        | GATTCharacteristicProperties.write,

        # Characteristic value
        CHARACTERISTIC_VALUE,

        # READ + WRITE
        GATTAttributePermissions.readable
        | GATTAttributePermissions.writeable
    )


    # --------------------------------------------------------
    # Start server
    # --------------------------------------------------------

    print(
        f"Starting BLE server: {DEVICE_NAME}"
    )

    await server.start()

    print(
        "BLE server started."
    )

    print(
        "Advertising..."
    )

    print(
        "Waiting for Android connection..."
    )


    # --------------------------------------------------------
    # Keep server alive
    # --------------------------------------------------------

    try:

        while True:

            await asyncio.sleep(1)

    except KeyboardInterrupt:

        print(
            "\nStopping BLE server..."
        )

    finally:

        await server.stop()

        print(
            "BLE server stopped."
        )


# ============================================================
# Main
# ============================================================

def main():

    if sys.platform == "win32":

        asyncio.set_event_loop_policy(
            asyncio.WindowsSelectorEventLoopPolicy()
        )


    loop = asyncio.new_event_loop()

    asyncio.set_event_loop(loop)


    try:

        loop.run_until_complete(
            run_ble_server(loop)
        )

    finally:

        loop.close()


# ============================================================
# Entry point
# ============================================================

if __name__ == "__main__":

    main()