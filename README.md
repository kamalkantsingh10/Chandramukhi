# Chandramukhi

An old valve radio gets a new life, with a Raspberry Pi 5 as its brain, a new voice and a screen.

She is still parts on a table. Every part has to work there before anything goes into the wooden cabinet.

## See her play

**Her first song.** The bars on her screen follow the loudness.

[![Her first song](documents/media/first-song.gif)](documents/media/first-song.mp4)

**Bass and treble.** The dials turn when the sound changes.

[![The bass and treble dials](documents/media/bass-and-treble-dials.gif)](documents/media/bass-and-treble-dials.mp4)

Click a picture for the video with sound.

## What works

| Part | State |
| --- | --- |
| Raspberry Pi 5, powered through the amplifier board | Works; the cooler must be refitted |
| Speaker: woofer and tweeter, each with its own amplifier channel | Works |
| Music from a phone over Bluetooth | Plays; the long test is still to come |
| FM and DAB+ radio | Plays DAB+; reception needs a better antenna place |
| AMOLED screen | Shows a picture; touch is still to come |
| Microphone | Not started |

## Try it

On the Pi, from this folder:

```bash
python3 -m demo.sound file song.mp3    # play a song, and try volume, bass and treble
python3 -m demo.bars                   # loudness bars and dials on the screen
python3 -m demo.tuner list             # the radio stations found
python3 -m demo.bluetooth              # what the phone is doing
```

The amplifier starts nearly silent on purpose. [The sound page](documents/wiki/sound.md) explains its level and which speaker wire goes where.

## Read more

- [Build log](documents/build-log/README.md): one story per part, with what went wrong
- `chandra/hardware/`: the Python functions for each part
- `demo/`: small programs that show each part working
- `deploy/`: the set-up scripts for the Pi

## Music in the videos

"Porch Swing Days - slower" and "Griphop" by Kevin MacLeod (incompetech.com), licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
