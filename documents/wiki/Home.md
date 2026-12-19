# Chandramukhi function wiki

Everything her hardware can do, as Python functions. Each component has its own page.

## Components

| Page | Component | Functions | Story | Status |
| --- | --- | --- | --- | --- |
| [system](system.md) | Raspberry Pi | 3 | 1.1 | works |
| [screen](screen.md) | AMOLED with touch | 6 | 1.2 | planned |
| [sound](sound.md) | Amplifier and speaker | 13 | 1.4 | works |
| [bluetooth](bluetooth.md) | Playing from a phone | 9 | 1.5 | planned |
| [microphone](microphone.md) | ReSpeaker | 4 | 1.6 | planned |
| [tuner](tuner.md) | FM and DAB+ radio | 6 | 1.7 | planned |
| [knobs](knobs.md) | Motorized knobs | 7 | 1.8 and 1.9 | planned |

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

## How it fits together

```text
Now:    demo script ───────────────► functions ─► component
Later:  voice ► Claude ► core ─────► functions ─► component
```

Claude asks the core, and the core calls the functions. Knobs and touch go through the core too, so they never disagree with the voice.

## Example

```python
from chandra.hardware import sound, tuner, knobs

sound.set_volume(40)     # every source plays at 40 %
tuner.play("srf-3")      # a real radio station
knobs.turn_to(1, 5)      # knob 1 turns itself to step 5
```

## Rules for every function

- It does one thing.
- If something goes wrong, it raises `HardwareError` with a readable message.
- Names starting with `on_` call your own function when something happens.
- It knows nothing about modes, menus or the AI.
- It is finished only when it works on the real hardware and its page here is up to date.

## All functions

| I want to… | Function |
| --- | --- |
| **Raspberry Pi** | |
| Checks how the Pi is doing | [`system.status`](system.md#systemstatus) |
| Restarts the Pi safely | [`system.restart`](system.md#systemrestart) |
| Shuts the Pi down safely | [`system.shutdown`](system.md#systemshutdown) |
| **Amplifier and speaker** | |
| Tells whether the amplifier is found | [`sound.is_ready`](sound.md#soundis_ready) |
| Silences the amplifier at once | [`sound.mute`](sound.md#soundmute) |
| Switches the sound back on | [`sound.unmute`](sound.md#soundunmute) |
| Plays a sound file | [`sound.play_file`](sound.md#soundplay_file) |
| Plays a quiet test tone, to check the woofer and tweeter | [`sound.play_tone`](sound.md#soundplay_tone) |
| Pauses the file that is playing | [`sound.pause`](sound.md#soundpause) |
| Continues the paused file | [`sound.resume`](sound.md#soundresume) |
| Ends the file that is playing | [`sound.stop`](sound.md#soundstop) |
| Sets the volume for every source | [`sound.set_volume`](sound.md#soundset_volume) |
| Sets the bass | [`sound.set_bass`](sound.md#soundset_bass) |
| Sets the treble | [`sound.set_treble`](sound.md#soundset_treble) |
| Lowers the music while she speaks or listens, then brings it back smoothly | [`sound.duck`](sound.md#soundduck) |
| Returns the current sound settings | [`sound.status`](sound.md#soundstatus) |
| **Playing from a phone** | |
| Lets a new phone find "Chandramukhi" and pair, for a short time | [`bluetooth.open_pairing`](bluetooth.md#bluetoothopen_pairing) |
| Ends pairing at once | [`bluetooth.close_pairing`](bluetooth.md#bluetoothclose_pairing) |
| Lists the paired devices | [`bluetooth.devices`](bluetooth.md#bluetoothdevices) |
| Removes a paired device | [`bluetooth.forget`](bluetooth.md#bluetoothforget) |
| Starts the music on the connected phone | [`bluetooth.play`](bluetooth.md#bluetoothplay) |
| Pauses the music on the phone | [`bluetooth.pause`](bluetooth.md#bluetoothpause) |
| Skips to the next song on the phone | [`bluetooth.next`](bluetooth.md#bluetoothnext) |
| Returns what the phone is doing | [`bluetooth.status`](bluetooth.md#bluetoothstatus) |
| Tells you when a phone connects, disconnects, plays or pauses | [`bluetooth.on_change`](bluetooth.md#bluetoothon_change) |
| **ReSpeaker** | |
| Records to a sound file | [`microphone.record`](microphone.md#microphonerecord) |
| Returns how loud the room is right now | [`microphone.level`](microphone.md#microphonelevel) |
| Delivers live sound piece by piece | [`microphone.stream`](microphone.md#microphonestream) |
| Tells whether the microphone is found | [`microphone.status`](microphone.md#microphonestatus) |
| **AMOLED with touch** | |
| Shows a web page full-screen | [`screen.show_page`](screen.md#screenshow_page) |
| Shows a short text in large letters | [`screen.show_text`](screen.md#screenshow_text) |
| Sets the brightness | [`screen.set_brightness`](screen.md#screenset_brightness) |
| Turns the picture on | [`screen.on`](screen.md#screenon) |
| Turns the picture off | [`screen.off`](screen.md#screenoff) |
| Tells you when the screen is touched | [`screen.on_touch`](screen.md#screenon_touch) |
| **FM and DAB+ radio** | |
| Searches for stations and remembers them | [`tuner.scan`](tuner.md#tunerscan) |
| Lists the stations from the last scan | [`tuner.stations`](tuner.md#tunerstations) |
| Plays a station through the speaker | [`tuner.play`](tuner.md#tunerplay) |
| Stops the radio | [`tuner.stop`](tuner.md#tunerstop) |
| Returns the text the station sends, such as the song | [`tuner.now_playing`](tuner.md#tunernow_playing) |
| Returns the current station and how well it is received | [`tuner.status`](tuner.md#tunerstatus) |
| **Motorized knobs** | |
| Sets how many clicks a knob has and where it starts | [`knobs.configure`](knobs.md#knobsconfigure) |
| Turns a knob by itself to a step | [`knobs.turn_to`](knobs.md#knobsturn_to) |
| Returns the step a knob is on | [`knobs.position`](knobs.md#knobsposition) |
| Stops any movement | [`knobs.stop`](knobs.md#knobsstop) |
| Tells you when a hand turns a knob | [`knobs.on_turn`](knobs.md#knobson_turn) |
| Tells you when a hand takes or releases a knob | [`knobs.on_grab`](knobs.md#knobson_grab) |
| Tells which knobs and boards are found | [`knobs.status`](knobs.md#knobsstatus) |

## Demos

| Script | Shows | Status |
| --- | --- | --- |
| `demo/system.py` | Raspberry Pi | works |
| `demo/sound.py` | Amplifier and speaker | works |
| `demo/bluetooth.py` | Playing from a phone | planned |
| `demo/microphone.py` | ReSpeaker | planned |
| `demo/screen.py` | AMOLED with touch | planned |
| `demo/tuner.py` | FM and DAB+ radio | planned |
| `demo/knobs.py` | Motorized knobs | planned |
| `demo/all.py` | Everything together, in one short show (Story 1.10) | planned |
