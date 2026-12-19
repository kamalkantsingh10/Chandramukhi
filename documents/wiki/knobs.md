# knobs: Motorized knobs

[← Home](Home.md)

Knobs that click, turn by themselves and always give way to a hand.

- **Connects:** Board A on GPIO14/15, board B on GPIO4/5; motors on 12 V.
- **Built in:** Stories 1.8 and 1.9
- **Code:** `chandra/hardware/knobs.py`
- **Demo:** `demo/knobs.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`knobs.configure`](#knobsconfigure) | Sets how many clicks a knob has and where it starts. It stops firmly at both ends. | planned |
| [`knobs.turn_to`](#knobsturn_to) | Turns a knob by itself to a step. If a hand holds it, it gives way. | planned |
| [`knobs.position`](#knobsposition) | Returns the step a knob is on. | planned |
| [`knobs.stop`](#knobsstop) | Stops any movement. | planned |
| [`knobs.on_turn`](#knobson_turn) | Tells you when a hand turns a knob. | planned |
| [`knobs.on_grab`](#knobson_grab) | Tells you when a hand takes or releases a knob. | planned |
| [`knobs.status`](#knobsstatus) | Tells which knobs and boards are found. | planned |

## Good to know

- What each knob controls is decided later, with the menus.
- The clicks and the giving way happen inside the motor boards, so they work even if the Pi is busy.

<a id="knobsconfigure"></a>

## knobs.configure(knob, steps, position=0)

Sets how many clicks a knob has and where it starts. It stops firmly at both ends.

- **You give it:** `knob`: 1, 2 or 3; `steps`: number of clicks; `position`: the starting step
- **You get back:** nothing

```python
knobs.configure(1, steps=10)
```

<a id="knobsturn_to"></a>

## knobs.turn_to(knob, step)

Turns a knob by itself to a step. If a hand holds it, it gives way.

- **You give it:** `knob`: 1, 2 or 3; `step`: where to go, counted from 0
- **You get back:** nothing

```python
knobs.turn_to(1, 5)
```

<a id="knobsposition"></a>

## knobs.position(knob)

Returns the step a knob is on.

- **You give it:** `knob`: 1, 2 or 3
- **You get back:** a number

```python
knobs.position(1)
```

<a id="knobsstop"></a>

## knobs.stop(knob)

Stops any movement.

- **You give it:** `knob`: 1, 2 or 3
- **You get back:** nothing

```python
knobs.stop(1)
```

<a id="knobson_turn"></a>

## knobs.on_turn(callback)

Tells you when a hand turns a knob.

- **You give it:** `callback`: your function; it gets the knob and its new step
- **You get back:** nothing

```python
knobs.on_turn(show_knob)
```

<a id="knobson_grab"></a>

## knobs.on_grab(callback)

Tells you when a hand takes or releases a knob.

- **You give it:** `callback`: your function; it gets the knob and whether it is held
- **You get back:** nothing

```python
knobs.on_grab(show_hand)
```

<a id="knobsstatus"></a>

## knobs.status()

Tells which knobs and boards are found.

- **You give it:** nothing
- **You get back:** boards and knobs found

```python
knobs.status()
```
