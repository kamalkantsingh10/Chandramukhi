# microphone: ReSpeaker

[← Home](Home.md)

Her ears. It removes her own music from what she hears.

- **Connects:** USB, straight into the Pi.
- **Built in:** Story 1.6
- **Code:** `chandra/hardware/microphone.py`
- **Demo:** `demo/microphone.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`microphone.record`](#microphonerecord) | Records to a sound file. | planned |
| [`microphone.level`](#microphonelevel) | Returns how loud the room is right now. | planned |
| [`microphone.stream`](#microphonestream) | Delivers live sound piece by piece. The wake word will use this in Phase 3. | planned |
| [`microphone.status`](#microphonestatus) | Tells whether the microphone is found. | planned |

## Good to know

- Nothing is recorded unless one of these functions is called.

<a id="microphonerecord"></a>

## microphone.record(seconds, path)

Records to a sound file.

- **You give it:** `seconds`: how long; `path`: where to save it
- **You get back:** nothing

```python
microphone.record(5, "test.wav")
```

<a id="microphonelevel"></a>

## microphone.level()

Returns how loud the room is right now.

- **You give it:** nothing
- **You get back:** a number from 0 to 100

```python
microphone.level()
```

<a id="microphonestream"></a>

## microphone.stream()

Delivers live sound piece by piece. The wake word will use this in Phase 3.

- **You give it:** nothing
- **You get back:** pieces of live sound

```python
for piece in microphone.stream(): ...
```

<a id="microphonestatus"></a>

## microphone.status()

Tells whether the microphone is found.

- **You give it:** nothing
- **You get back:** found or not

```python
microphone.status()
```
