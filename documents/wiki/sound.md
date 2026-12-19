# sound: Amplifier and speaker

[← Home](Home.md)

Her voice. Every sound, from any source, goes through here.

- **Connects:** DigiAMP+ on the GPIO pins; woofer on one channel, tweeter with its capacitor on the other.
- **Built in:** Story 1.4
- **Code:** `chandra/hardware/sound.py`
- **Demo:** `demo/sound.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`sound.is_ready`](#soundis_ready) | Tells whether the amplifier is found. | works |
| [`sound.mute`](#soundmute) | Silences the amplifier at once. | works |
| [`sound.unmute`](#soundunmute) | Switches the sound back on. | works |
| [`sound.play_file`](#soundplay_file) | Plays a sound file. | works |
| [`sound.play_tone`](#soundplay_tone) | Plays a quiet test tone, to check the woofer and tweeter. | works |
| [`sound.pause`](#soundpause) | Pauses the file that is playing. | works |
| [`sound.resume`](#soundresume) | Continues the paused file. | works |
| [`sound.stop`](#soundstop) | Ends the file that is playing. | works |
| [`sound.set_volume`](#soundset_volume) | Sets the volume for every source. | works |
| [`sound.set_bass`](#soundset_bass) | Sets the bass. | works |
| [`sound.set_treble`](#soundset_treble) | Sets the treble. | works |
| [`sound.duck`](#soundduck) | Lowers the music while she speaks or listens, then brings it back smoothly. | works |
| [`sound.status`](#soundstatus) | Returns the current sound settings. | works |

## Good to know

- All functions were heard through the speaker on 2026-12-19.
- **Amplifier terminals:** with the 12 V socket on the left, − is left and + is right on both. The woofer (channel 0) is on the terminal further from the socket; the tweeter, through its capacitor (channel 1), on the nearer one. Never swap them.
- **Amplifier level:** it starts at −40 dB, which is nearly silent. −10 dB is the level used on the table (`amixer -c DigiAMP sset Digital 187`; 127 is −40 dB). The final level is chosen once she is in the cabinet.
- `duck` lowers everything, also her own voice. Her voice needs its own way around it before she can speak over music (Epic 4).
- Below 30 % volume the bass is lifted a little by itself, so quiet music does not sound thin.

<a id="soundis_ready"></a>

## sound.is_ready()

Tells whether the amplifier is found.

- **You give it:** nothing
- **You get back:** yes or no

```python
sound.is_ready()
```

<a id="soundmute"></a>

## sound.mute()

Silences the amplifier at once.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Be quiet."

```python
sound.mute()
```

<a id="soundunmute"></a>

## sound.unmute()

Switches the sound back on.

- **You give it:** nothing
- **You get back:** nothing

```python
sound.unmute()
```

<a id="soundplay_file"></a>

## sound.play_file(path)

Plays a sound file.

- **You give it:** `path`: where the file is
- **You get back:** nothing
- **Later, you could say:** "Play that song."

```python
sound.play_file("music/test.mp3")
```

<a id="soundplay_tone"></a>

## sound.play_tone(frequency, seconds)

Plays a quiet test tone, to check the woofer and tweeter.

- **You give it:** `frequency`: pitch in Hz; low tones reach the woofer, high tones the tweeter; `seconds`: how long
- **You get back:** nothing

```python
sound.play_tone(440, 2)
```

<a id="soundpause"></a>

## sound.pause()

Pauses the file that is playing.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Pause."

```python
sound.pause()
```

<a id="soundresume"></a>

## sound.resume()

Continues the paused file.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Carry on."

```python
sound.resume()
```

<a id="soundstop"></a>

## sound.stop()

Ends the file that is playing.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Stop."

```python
sound.stop()
```

<a id="soundset_volume"></a>

## sound.set_volume(percent)

Sets the volume for every source.

- **You give it:** `percent`: 0 to 100
- **You get back:** nothing
- **Later, you could say:** "A little softer."

```python
sound.set_volume(40)
```

<a id="soundset_bass"></a>

## sound.set_bass(level)

Sets the bass.

- **You give it:** `level`: −3 to +6 dB
- **You get back:** nothing
- **Later, you could say:** "More bass."

```python
sound.set_bass(3)
```

<a id="soundset_treble"></a>

## sound.set_treble(level)

Sets the treble.

- **You give it:** `level`: −3 to +6 dB
- **You get back:** nothing
- **Later, you could say:** "Less sharp."

```python
sound.set_treble(-1)
```

<a id="soundduck"></a>

## sound.duck(on)

Lowers the music while she speaks or listens, then brings it back smoothly.

- **You give it:** `on`: `True` to lower, `False` to bring back
- **You get back:** nothing

```python
sound.duck(True)
```

<a id="soundstatus"></a>

## sound.status()

Returns the current sound settings.

- **You give it:** nothing
- **You get back:** volume, bass, treble, muted or not, file playing
- **Later, you could say:** "How loud are you?"

```python
sound.status()
```
