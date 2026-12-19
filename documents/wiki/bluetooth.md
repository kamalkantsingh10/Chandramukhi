# bluetooth: Playing from a phone

[← Home](Home.md)

Makes her a Bluetooth speaker for a phone, tablet or laptop.

- **Connects:** Built into the Pi; nothing to connect.
- **Built in:** Story 1.5
- **Code:** `chandra/hardware/bluetooth.py`
- **Demo:** `demo/bluetooth.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`bluetooth.open_pairing`](#bluetoothopen_pairing) | Lets a new phone find "Chandramukhi" and pair, for a short time. | works |
| [`bluetooth.close_pairing`](#bluetoothclose_pairing) | Ends pairing at once. | works |
| [`bluetooth.devices`](#bluetoothdevices) | Lists the paired devices. | planned |
| [`bluetooth.forget`](#bluetoothforget) | Removes a paired device. It must pair again to connect. | planned |
| [`bluetooth.play`](#bluetoothplay) | Starts the music on the connected phone. | planned |
| [`bluetooth.pause`](#bluetoothpause) | Pauses the music on the phone. | planned |
| [`bluetooth.next`](#bluetoothnext) | Skips to the next song on the phone. | planned |
| [`bluetooth.status`](#bluetoothstatus) | Returns what the phone is doing. | planned |
| [`bluetooth.on_change`](#bluetoothon_change) | Tells you when a phone connects, disconnects, plays or pauses. | planned |

## Good to know

- All functions are written. Those still marked "planned" wait for a test with a real phone.
- Pairing closes as soon as one new phone has paired.
- Only music comes in. She makes no calls and cannot send sound to headphones.
- `play`, `pause` and `next` depend on the phone and the app allowing it.

<a id="bluetoothopen_pairing"></a>

## bluetooth.open_pairing(seconds=120)

Lets a new phone find "Chandramukhi" and pair, for a short time.

- **You give it:** `seconds`: how long; two minutes unless you say otherwise
- **You get back:** nothing
- **Later, you could say:** "Connect to my phone."

```python
bluetooth.open_pairing()
```

<a id="bluetoothclose_pairing"></a>

## bluetooth.close_pairing()

Ends pairing at once.

- **You give it:** nothing
- **You get back:** nothing

```python
bluetooth.close_pairing()
```

<a id="bluetoothdevices"></a>

## bluetooth.devices()

Lists the paired devices.

- **You give it:** nothing
- **You get back:** a list of names
- **Later, you could say:** "Which phones do you know?"

```python
bluetooth.devices()
```

<a id="bluetoothforget"></a>

## bluetooth.forget(device)

Removes a paired device. It must pair again to connect.

- **You give it:** `device`: a name from `devices()`
- **You get back:** nothing

```python
bluetooth.forget("Old phone")
```

<a id="bluetoothplay"></a>

## bluetooth.play()

Starts the music on the connected phone.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Play."

```python
bluetooth.play()
```

<a id="bluetoothpause"></a>

## bluetooth.pause()

Pauses the music on the phone.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Pause."

```python
bluetooth.pause()
```

<a id="bluetoothnext"></a>

## bluetooth.next()

Skips to the next song on the phone.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Next song."

```python
bluetooth.next()
```

<a id="bluetoothstatus"></a>

## bluetooth.status()

Returns what the phone is doing.

- **You give it:** nothing
- **You get back:** connected device, playing or not, song if the phone sends it
- **Later, you could say:** "What is playing?"

```python
bluetooth.status()
```

<a id="bluetoothon_change"></a>

## bluetooth.on_change(callback)

Tells you when a phone connects, disconnects, plays or pauses.

- **You give it:** `callback`: your function to call
- **You get back:** nothing

```python
bluetooth.on_change(show_phone)
```
