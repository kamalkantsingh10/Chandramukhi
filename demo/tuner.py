"""Shows the radio stick working.

python3 -m demo.tuner                  show what is playing
python3 -m demo.tuner scan dab         search for stations: dab (about four minutes) or fm
python3 -m demo.tuner list             list the stations found
python3 -m demo.tuner play radio-24    play a station from the list
python3 -m demo.tuner stop             stop the radio
"""

import sys

from chandra.hardware import HardwareError, tuner


def show_list(found):
    for station in sorted(found, key=lambda one: -one["strength"]):
        print(f"{station['id']:<24} {station['name']:<20} {station['band']:<4} {station['channel']:<6} {station['strength']} dB")
    print(f"{len(found)} stations")


def show_status():
    now = tuner.status()
    if now["playing"]:
        print(f"Playing {now['station']} ({now['strength']} dB): {tuner.now_playing() or 'no text yet'}")
    else:
        print("The radio is off.")


def main(action="status", value=None):
    if action == "status":
        show_status()
    elif action == "scan" and value:
        print("Searching...")
        show_list(tuner.scan(value))
    elif action == "list":
        show_list(tuner.stations())
    elif action == "play" and value:
        tuner.play(value)
        show_status()
    elif action == "stop":
        tuner.stop()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except HardwareError as error:
        sys.exit(str(error))
