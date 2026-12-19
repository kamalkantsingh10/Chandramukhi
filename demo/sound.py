"""Shows the amplifier and speaker working.

python3 -m demo.sound                  show the sound settings
python3 -m demo.sound tone 440         play a quiet test tone for two seconds
python3 -m demo.sound file song.mp3    play a file and try the volume, bass and treble
python3 -m demo.sound volume 30        set the volume, 0 to 100
python3 -m demo.sound mute | unmute | pause | resume | stop
"""

import sys
import time

from chandra.hardware import HardwareError, sound


def show():
    if not sound.is_ready():
        sys.exit("The amplifier is not found.")
    for name, value in sound.status().items():
        print(f"{name:<8} {value}")


def step(text, action, *values):
    print(text)
    action(*values)
    time.sleep(4)


def play(path):
    before = sound.status()["volume"]
    sound.play_file(path)
    try:
        step("Playing", sound.set_volume, before)
        step("More bass", sound.set_bass, 6)
        step("Normal bass", sound.set_bass, 0)
        step("More treble", sound.set_treble, 6)
        step("Normal treble", sound.set_treble, 0)
        step("Softer, as if she speaks", sound.duck, True)
        step("Back", sound.duck, False)
        step("Muted", sound.mute)
        step("Sound on", sound.unmute)
        step("Paused", sound.pause)
        step("Going on", sound.resume)
    finally:
        sound.set_bass(0)
        sound.set_treble(0)
        sound.duck(False)
        sound.unmute()
        sound.stop()


def main(action="status", *values):
    simple = {"mute": sound.mute, "unmute": sound.unmute, "pause": sound.pause, "resume": sound.resume, "stop": sound.stop}
    if action == "status":
        show()
    elif action == "tone" and values:
        sound.play_tone(float(values[0]), 2)
    elif action == "file" and values:
        play(values[0])
    elif action == "volume" and values:
        sound.set_volume(int(values[0]))
        show()
    elif action in simple:
        simple[action]()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:])
    except HardwareError as error:
        sys.exit(str(error))
