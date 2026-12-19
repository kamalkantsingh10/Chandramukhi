"""Shows the Bluetooth speaker working.

python3 -m demo.bluetooth                  show what the phone is doing
python3 -m demo.bluetooth pair             let a new phone pair, for two minutes
python3 -m demo.bluetooth close            end pairing at once
python3 -m demo.bluetooth list             list the paired devices
python3 -m demo.bluetooth forget "Name"    remove a paired device
python3 -m demo.bluetooth watch            show every change until Ctrl+C
python3 -m demo.bluetooth play | pause | next
"""

import sys
import time

from chandra.hardware import HardwareError, bluetooth


def show(now):
    if now["connected"] is None:
        print("No phone is connected.")
        return
    song = " by ".join(text for text in (now["song"], now["artist"]) if text)
    print(f"{now['connected']}: {'playing' if now['playing'] else 'not playing'} {song}".rstrip())


def pair():
    known = set(bluetooth.devices())
    bluetooth.open_pairing()
    print('Open your phone\'s Bluetooth settings and choose "Chandramukhi". Two minutes left.')
    end = time.monotonic() + 120
    while time.monotonic() < end:
        new = set(bluetooth.devices()) - known
        if new:
            print(f"Paired: {', '.join(new)}")
            return
        time.sleep(1)
    print("No new phone. Pairing is closed.")


def watch():
    show(bluetooth.status())
    bluetooth.on_change(show)
    while True:
        time.sleep(1)


def main(action="status", value=None):
    simple = {
        "pair": pair, "close": bluetooth.close_pairing, "watch": watch,
        "play": bluetooth.play, "pause": bluetooth.pause, "next": bluetooth.next,
    }
    if action == "status":
        show(bluetooth.status())
    elif action == "list":
        print("\n".join(bluetooth.devices()) or "No paired devices.")
    elif action == "forget" and value:
        bluetooth.forget(value)
    elif action in simple:
        simple[action]()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except HardwareError as error:
        sys.exit(str(error))
    except KeyboardInterrupt:
        pass
