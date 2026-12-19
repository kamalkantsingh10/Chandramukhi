# Chandramukhi: The Knob Surprise

> **Update, 2026-12-19:** the knobs are no longer a secret. They may appear in the plans, the build log and the videos.

*2026-11-14 · Kamal Singh*

This part of the build is left out of the main build plan on purpose. The self-turning knobs are revealed only at the end of the video. Film this work separately, and keep it out of the build episodes.

## What it is

The middle and right knobs (volume and tuning) get motors. The third knob is decided later; for now it is a plain passive potentiometer or stays free. When she acts, a knob turns by itself. When you take hold of one, she yields silently: the hand always wins.

## Parts

**MKS 2804 gimbal motor with built-in AS5600 sensor** (one per motorized knob)

![MKS 2804 gimbal motor with integrated AS5600 encoder](images/mks-2804-motor.png)

**Makerbase MKS ESP32 dual SimpleFOC board** (drives both motors)

![Makerbase MKS ESP32 FOC V2.0 dual motor board](images/mks-esp32-foc-dual.png)

## Steps

1. **Mount the motors.** Fix each motor on the inner frame so its axis lines up exactly with the original shaft hole.
2. **Make the shaft extensions.** Use a short 6 mm rod, or whatever matches the knob's bore, held in the motor's hollow shaft by a printed or turned adapter. It passes through the original front hole, and the original knob pushes onto it.
3. **Check for rubbing.** The knob must turn freely without touching the wood. Use a printed bushing in the old hole if needed.
4. **Wire the motors.** Wire both motors to the board: three phase wires each, plus the AS5600 sensor on I2C. The AS5600 has a fixed I2C address, so put each sensor on its own I2C bus; the board has two.
5. **Connect the boards.** There are now four motors on two boards. Power both from the 12 V rail and connect them to the Pi's GPIO serial pins: board A to GPIO14/15, board B to GPIO4/5 (changed 2026-12-19). USB is only for loading the firmware.
6. **Flash the firmware.** Flash the haptic firmware, which handles detents, end stops, self-turning and capped torque.
7. **Connect it to the Pi.** The Pi sends feel profiles and receives knob events. It scans real radio stations and sends their positions to the tuning knob as click points.

## The reveal

At the end of the film, after the build: "Chandramukhi, a little softer", and the volume knob turns by itself. Then reach for it, and she yields.

## Open items

- [ ] Design the motor adapters once the knob shafts are measured.
- [ ] Decide the third knob: passive potentiometer, or left free.

## Image sources

Makerbase product images, from the [MKS-ESP32FOC repository](https://github.com/makerbase-motor/MKS-ESP32FOC).
