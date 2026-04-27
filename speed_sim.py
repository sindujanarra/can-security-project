import can
import time

bus = can.interface.Bus(channel='vcan0', interface='socketcan')

speed = 0

while True:
    speed += 5

    msg = can.Message(
        arbitration_id=0x100,
        data=[speed, 0, 0, 0],
        is_extended_id=False
    )

    bus.send(msg)
    print(f"Speed sent: {speed}")
    time.sleep(1)
