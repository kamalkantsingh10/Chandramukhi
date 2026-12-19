---
story: "1.2"
title: "Her name in lights"
date: 2026-12-19
visibility: public
status: draft   # finish when touch works
---

# Her name in lights

*Photo to add: the screen showing "Chandramukhi".*

## What I added today

- **5.5-inch AMOLED touch screen**, 1920 × 1080.

## How it connects

The picture goes over HDMI to the Pi's second micro-HDMI port. Touch should go over USB, but the Pi does not see it yet.

## The moment it worked

*To write by Kamal.*

After a restart the screen shows **Chandramukhi**, white on black. I was first offered a glowing moon, because her name means "moon-faced". I said no: simple name.

A small line under the name says what is happening: "Starting...", "Ready" with the time, a USB part that was just plugged in, or what is being installed.

## What went wrong

- **The name appeared, then the screen went black.** The Pi starts with a temporary screen and swaps it for the real one about 0.6 seconds later. The name was drawn on the temporary one. Now the program waits for the real screen. It passed three restarts in a row.
- **The Pi renamed itself once.** After one restart it was `chandramukhi-2.local` on the network, because it thought its own name was taken. It has not happened again in the four restarts since.

## Measured

| What | Value |
| --- | --- |
| Picture | 1920 × 1080 |
| 5 V on the Pi with the amplifier and screen | 4.91 to 4.93 V, no low-voltage warning |

## Next

Find out where the screen's USB cable must go for touch, then a test page, brightness and the `screen` functions.
