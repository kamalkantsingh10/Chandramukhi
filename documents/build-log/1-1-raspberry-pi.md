---
story: "1.1"
title: "The brain wakes up"
date: 2026-12-19
visibility: public
---

# The brain wakes up

*Photo to add: the Pi on the table with its cooler.*

## What I added today

A Raspberry Pi 5 with 8 GB of memory, its active cooler and a 64 GB memory card. It will become the brain of a 1930s valve radio. For now, it is a small board on a table.

It runs Raspberry Pi OS Lite, the version without a desktop. The radio has its own screen design, so icons and windows would only be in the way.

## How it connects

Just one cable: a USB-C charger. Everything else goes over Wi-Fi from my laptop.

The memory card is split in two: 24 GB for the system and 34 GB for music. If I ever reinstall the system, the songs stay.

## The moment it worked

I asked the Pi how it was doing, using the first Python function of the whole project:

```text
Temperature      53.2 °C
Power            fine
Speed            fine
Free for system  19.1 GB
Free for music   34.0 GB
```

Then I told it to restart. It was back in 28 seconds.

## What went wrong

- **I wrote the wrong system first.** I chose the desktop version because the radio has a screen. A screen doesn't need a desktop, so I wrote the card again.
- **The card tool dropped my settings.** An older Raspberry Pi Imager wrote the card but left out my user name, Wi-Fi and login key. A small script now adds them and creates the music partition.
- **The power was too weak.** The Pi ran, but got only 4.6 to 4.7 volts and slowed itself down. The supply was offering 0.9 amps, not 3. An Apple laptop charger fixed it.

A Pi that starts isn't always a Pi with enough power. Ask it: `vcgencmd get_throttled` should answer `0x0`.

## Measured

| What | Value |
| --- | --- |
| Ten minutes at full load: hottest | 63 °C |
| Ten minutes at full load: speed | 2.4 GHz throughout, never slowed down |
| Voltage, idle | about 5.05 V |
| Voltage, full load: lowest | 4.84 V, no warning |
| Fan, full load | up to about 5,050 turns per minute |
| Restart | 28 seconds |
| Current on the 12 V rail | not used yet |

## Next

The 12 V supply and the amplifier, and then her first song.
