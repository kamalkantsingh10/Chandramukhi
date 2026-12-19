---
story: "1.7"
title: "Sixty-seven stations from the air"
date: 2026-12-19
visibility: public
status: draft   # finish after the first station plays through the speaker
---

# Sixty-seven stations from the air

*Photos to add: the radio stick and its antenna.*

## What I added today

- **RTL-SDR Blog V4L**, a USB stick that receives FM and DAB+.

## How it connects

The antenna goes on the stick, and the stick goes into a USB port on the Pi.

## The moment it worked

*To write by Kamal.*

The first full DAB+ scan found 50 stations. Later the same day a second scan found 67, now with the SRF stations:

| Channel | Group | Signal (SNR) | Stations | Some of them |
| --- | --- | --- | --- | --- |
| 7D | SMC D02 | 14 | 18 | Radio 24, Energy Zürich, Radio Zürisee, Rete Tre |
| 7A | SMC D03 N-CH | 10 | 16 | Swiss Classic, Swiss Jazz, Klassik Radio, Couleur 3 |
| 11B | OAS BW (Germany) | 11 | 16 | antenne1, bigFM, egoFM |
| 12C | SRG | 7 | 17 | SRF 1, SRF 3, SRF 4 News, Swiss Pop |

Radio 24 was the first station she decoded. Its song title came along too: Calvin Harris, "Blame". Nobody heard it, because the speaker was not connected yet; only the level meter moved.

On FM the strongest signals were at 90.3, 92.2, 90.9 and 89.1 MHz.

## What went wrong

- **The first scan found nothing.** The stick is a newer model, the V4L. Debian's driver does not know it and receives no signal. The maker's own driver fixed it.
- **The Pi's built-in TV driver took the stick first.** It is now blocked.

- **The radio player made the Pi hot.** Started without an input, it asked for a station name 23,300 times in 25 seconds and the Pi reached 76 °C. With an open input it needs about a fifth of one processor core.

## Measured

| What | Value |
| --- | --- |
| 5 V on the Pi with the amplifier, screen and stick | 4.88 to 4.92 V, no low-voltage warning |
| Data lost by the stick in 10 seconds | 0 |
| Pi temperature, cooler still removed | 70 °C after building the driver, 69 °C after the scan |

## Next

Play one FM and one DAB+ station through the speaker for ten minutes each, and compare antenna places.
