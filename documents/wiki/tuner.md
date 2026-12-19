# tuner: FM and DAB+ radio

[← Home](Home.md)

Real radio stations from the antenna, without internet.

- **Connects:** RTL-SDR stick on a short USB extension, with its antenna.
- **Built in:** Story 1.7
- **Code:** `chandra/hardware/tuner.py`
- **Demo:** `demo/tuner.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`tuner.scan`](#tunerscan) | Searches for stations and remembers them. | works |
| [`tuner.stations`](#tunerstations) | Lists the stations from the last scan. | works |
| [`tuner.play`](#tunerplay) | Plays a station through the speaker. | planned |
| [`tuner.stop`](#tunerstop) | Stops the radio. | works |
| [`tuner.now_playing`](#tunernow_playing) | Returns the text the station sends, such as the song. | works |
| [`tuner.status`](#tunerstatus) | Returns the current station and how well it is received. | works |

## Good to know

- The stick is an RTL-SDR Blog V4L. It receives nothing with Debian's driver, so `deploy/radio/install.sh` installs the maker's driver.
- `play` is written and its sound reaches the amplifier. It is marked "works" once a station has been heard through the speaker.
- A DAB+ scan takes about four minutes, an FM scan a few seconds.
- FM stations have no names yet, only their frequency, and send no text.
- It plays one station at a time and cannot scan while playing.

<a id="tunerscan"></a>

## tuner.scan(band)

Searches for stations and remembers them.

- **You give it:** `band`: `"fm"` or `"dab"`
- **You get back:** the stations found
- **Later, you could say:** "Look for stations."

```python
tuner.scan("dab")
```

<a id="tunerstations"></a>

## tuner.stations()

Lists the stations from the last scan.

- **You give it:** nothing
- **You get back:** names, band and signal strength
- **Later, you could say:** "Which stations do you get?"

```python
tuner.stations()
```

<a id="tunerplay"></a>

## tuner.play(station)

Plays a station through the speaker.

- **You give it:** `station`: a station from `stations()`
- **You get back:** nothing
- **Later, you could say:** "Play SRF 3."

```python
tuner.play("srf-3")   # the id from stations()
```

<a id="tunerstop"></a>

## tuner.stop()

Stops the radio.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Radio off."

```python
tuner.stop()
```

<a id="tunernow_playing"></a>

## tuner.now_playing()

Returns the text the station sends, such as the song.

- **You give it:** nothing
- **You get back:** the text, or nothing
- **Later, you could say:** "What song is this?"

```python
tuner.now_playing()
```

<a id="tunerstatus"></a>

## tuner.status()

Returns the current station and how well it is received.

- **You give it:** nothing
- **You get back:** playing or not, the station, and its signal strength at the last scan

```python
tuner.status()
```
