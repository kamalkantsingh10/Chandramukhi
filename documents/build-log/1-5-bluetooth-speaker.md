---
story: "1.5"
title: "A speaker for my phone"
date: 2026-12-19
visibility: public
status: draft   # finish after the first song from the phone
---

# A speaker for my phone

*Photo to add: the phone showing "Chandramukhi" in its Bluetooth list.*

## What I added today

Nothing to buy or connect: Bluetooth is built into the Raspberry Pi. Only software was added.

## How it connects

The phone sends music to the Pi, and the Pi plays it through the same sound path as everything else, so volume, bass and treble work for it too.

She only receives music. She makes no calls and does not send sound to headphones. A new phone can find her only while pairing is open: two minutes, or until one phone has paired.

## The moment it worked

*To write by Kamal.*

## What went wrong

- **"Pairing is open" came too early.** The second time, the program read the old log and believed it. Now it starts with an empty log; opening and closing worked eight times out of eight.

## Measured

*After the first song: 30 minutes without dropouts, and how far away the phone can be.*

## Next

Pair the phone, play a song, walk away and come back.
