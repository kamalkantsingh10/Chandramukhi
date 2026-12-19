# system: Raspberry Pi

[← Home](Home.md)

The brain. Everything else connects to it.

- **Connects:** Powered by the DigiAMP+ through the GPIO pins (by USB-C only before the amplifier is fitted).
- **Built in:** Story 1.1
- **Code:** `chandra/hardware/system.py`
- **Demo:** `demo/system.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`system.status`](#systemstatus) | Checks how the Pi is doing. | works |
| [`system.restart`](#systemrestart) | Restarts the Pi safely. | works |
| [`system.shutdown`](#systemshutdown) | Shuts the Pi down safely. Use it before unplugging the power. | works |

## Good to know

- Check `status()` after adding each new part: a low-voltage warning means the part draws too much, or the charger or cable is too weak.

<a id="systemstatus"></a>

## system.status()

Checks how the Pi is doing.

- **You give it:** nothing
- **You get back:** a dictionary with `temperature_c`, `low_voltage`, `low_voltage_since_start`, `slowed_down`, `slowed_down_since_start`, `free_system_gb`, `free_music_gb`, `uptime_minutes`
- **Later, you could say:** "How are you feeling?"

```python
from chandra.hardware import system

now = system.status()
print(now["temperature_c"])   # 53.2
print(now["low_voltage"])     # False
```

On the Pi: `python3 -m demo.system`

<a id="systemrestart"></a>

## system.restart()

Restarts the Pi safely.

- **You give it:** nothing
- **You get back:** nothing

```python
system.restart()
```

On the Pi: `python3 -m demo.system restart`. She is back after about 28 seconds.

<a id="systemshutdown"></a>

## system.shutdown()

Shuts the Pi down safely. Use it before unplugging the power.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Good night, switch off."

```python
system.shutdown()
```

On the Pi: `python3 -m demo.system shutdown`. Unplug the power when the light is red.
