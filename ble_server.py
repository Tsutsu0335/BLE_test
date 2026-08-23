import asyncio
import sys
import threading

from bless import (
    BlessServer,
    GATTCharacteristicProperties,
    GATTAttributePermissions,
)


# ============================================================
# BLE device settings
# ============================================================

DEVICE_NAME = "MyBLE-PC"

SERVICE_UUID = "A07498CA-AD5B-474E-940D-16F1FBE7E8CD"

CHARACTERISTIC_UUID = "51FF12BB-3ED8-46E5-B4F9-D64E2FEC021B"


# ============================================================
# BLE server
# ============================================================

async def run_ble_server(loop):

    # Create BLE GATT Server
    server = BlessServer(
        name=DEVICE_NAME,
        loop=loop
    )

    # --------------------------------------------------------
    # Create Service
    # --------------------------------------------------------

    await server.add_new_service(
        SERVICE_UUID
    )

    # --------------------------------------------------------
    # Create Characteristic
    #
    # Properties:
    #   READ  : Android can read data
    #   WRITE : Android can write data
    #
    # Permissions:
    #   READABLE  : Read is allowed
    #   WRITEABLE : Write is allowed
    # --------------------------------------------------------

    await server.add_new_characteristic(
        SERVICE_UUID,
        CHARACTERISTIC_UUID,

        GATTCharacteristicProperties.read
        | GATTCharacteristicProperties.write,

        None,

        GATTAttributePermissions.readable
        | GATTAttributePermissions.writeable
    )

    # --------------------------------------------------------
    # Start BLE server
    # --------------------------------------------------------

    print(f"Starting BLE server: {DEVICE_NAME}")

    await server.start()

    print("BLE server started.")
    print("Advertising...")
    print("Press Ctrl+C to stop.")

    try:

        while True:
            await asyncio.sleep(1)

    except KeyboardInterrupt:
        pass

    finally:

        print("Stopping BLE server...")

        await server.stop()

        print("BLE server stopped.")


# ============================================================
# Main
# ============================================================

def main():

    # Windows BLE backend requires a specific event-loop handling.
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(
            asyncio.WindowsSelectorEventLoopPolicy()
        )

    loop = asyncio.get_event_loop()

    try:

        loop.run_until_complete(
            run_ble_server(loop)
        )

    except KeyboardInterrupt:

        print("\nProgram stopped.")


if __name__ == "__main__":
    main()