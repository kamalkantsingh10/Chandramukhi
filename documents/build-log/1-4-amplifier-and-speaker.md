---
story: "1.4"
title: "Giving her a voice"
date: 2026-12-19
visibility: public
---

# Giving her a voice

*Photos to add: the DigiAMP+ on the Pi; the speaker's two pairs of gold tabs; the wiring with the capacitor; a clip of the first song.*

## What I added today

- **Raspberry Pi DigiAMP+**, an amplifier board that sits on the Pi. It also powers the Pi, so the USB-C charger is gone.
- **12 V, 6 A power supply**, plugged into the DigiAMP+.
- **SB Acoustics SB16PFCR25-4-COAX**, a 6-inch speaker with a small tweeter in the middle of the woofer.
- **Mundorf ECAP100-33**, a 33 µF capacitor that helps to protect the tweeter.

## How it connects

The amplifier has two outputs, normally left and right. Here, one drives the woofer and the other the tweeter.

| From | To |
| --- | --- |
| Woofer output + | Woofer, wide tab |
| Woofer output − | Woofer, narrow tab |
| Tweeter output + | Capacitor, then tweeter, wide tab |
| Tweeter output − | Tweeter, narrow tab |

The two minus wires must never touch each other.

The woofer is on the terminal further from the 12 V socket, the tweeter on the nearer one. With the socket on the left, minus is on the left and plus on the right.

**Which tabs are the tweeter's?** A multimeter can't easily tell: the woofer measures 3.2 Ω and the tweeter 3.0 Ω. The wires can. The tweeter's side has a thin black cable running over the magnet and a red wire. The woofer's side has two braided silver wires going to the cone.

## The filter

Low notes would destroy the tweeter. The capacitor blocks only those below about 1.2 kHz, and gently, but the tweeter is rated for use from 3.5 kHz. So a program called CamillaDSP (version 4.1.3) splits the sound first: low notes to the woofer, high notes to the tweeter.

I measured it with test tones before connecting the speaker:

| Tone | To the woofer | To the tweeter |
| --- | --- | --- |
| 50 Hz | 0.0 dB | −148.9 dB |
| 500 Hz | 0.0 dB | −68.2 dB |
| 1,300 Hz | −0.1 dB | −35.1 dB |
| 3,500 Hz | −6.0 dB | −6.0 dB |
| 10,000 Hz | −41.4 dB | −0.1 dB |

At 3,500 Hz they share the note equally. The tweeter's signal also has a hard limit. Every program plays into the filter, and while it runs, only the filter can play to the amplifier.

## The moment it worked

First there was silence. I played tone after tone and heard nothing. I measured the joints, swapped the outputs and checked the plugs. All of it was fine. The tones were simply too quiet: the amplifier was turned down on purpose, to protect the speaker.

Then one louder tone, ten seconds long, and there she was.

The tweeter came next. Before connecting it, I checked with the multimeter that the capacitor really was in its wire. Two thin, high beeps, and both halves worked.

At 20:11 she played her first song: "Porch Swing Days" by Kevin MacLeod. Her screen shows the loudness as moving bars, and bass and treble as two dials that turn when the sound changes.

## What went wrong

- **The cooler didn't fit under the amplifier.** I took it off for now. The Pi runs at 41 to 58 °C on light work without it. It needs a taller connector and longer spacers before any heavy work, and before she goes into the cabinet.
- **I have a bigger speaker than I planned.** My list said the 5-inch SB13, but mine is the 6-inch SB16. The old speaker hole is roughly 140 mm and the new basket is 144.5 mm, so it has to be mounted from behind, on a ring. The hole stays as it is.
- **Soldering is my nemesis.** I couldn't get it to stick at all. So I wrapped the wires tightly around the speaker's tabs and sealed the joints with liquid insulation tape. The woofer measures 4.5 Ω through its wires, so the joints conduct. Push-on connectors may replace them later.
- **Silence is not always a fault.** I looked for a broken wire for about a quarter of an hour. The lesson: start quiet, but know how quiet. −20 dB on the amplifier was too soft to notice, −10 dB was fine.
- **The amplifier unmuted itself.** I expected it to stay silent until told otherwise, but its driver switches it on as soon as the filter starts.

## Measured

| What | Value |
| --- | --- |
| Pi voltage, powered by the DigiAMP+ | 4.97 to 4.99 V, no low-voltage warning |
| Woofer through its wires | 3.7 Ω (4.5 Ω on the first try) |
| Tweeter through its capacitor | OL: no direct path, as it should be |
| Bass +6 / treble +6 | about 6 dB more at the woofer / 5 dB more at the tweeter |
| Distorted samples during the sound tests | 0 |
| Pi temperature while playing, without its cooler | 58 to 66 °C |
| 12 V supply on the multimeter | not measured yet |
| Current on the 12 V rail with everything so far | not measured yet |

## Next

Music from my phone, for longer than one song.

*Music: "Porch Swing Days - slower" and "Griphop" by Kevin MacLeod (incompetech.com), licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).*
