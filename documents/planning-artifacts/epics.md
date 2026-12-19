---
status: final
stepsCompleted: [1, 2, 3, 4]
inputDocuments:
  - documents/planning-artifacts/prds/prd-Chandramukhi-2026-12-01/prd.md
  - documents/planning-artifacts/architecture/architecture-Chandramukhi-2026-12-01/ARCHITECTURE-SPINE.md
  - documents/planning-artifacts/chandramukhi-features.md
  - documents/planning-artifacts/chandramukhi-knobs-surprise.md
  - documents/planning-artifacts/chandramukhi-materials-list.md
  - https://claude.ai/artifact/NHKnD78MGc4r9Lwkjf9CBg
---

# Chandramukhi - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for Chandramukhi, decomposing the requirements from the PRD, the final screen design and the architecture spine into implementable stories. The phases and epic order were set by Kamal on 2026-12-19 and replace the six-epic order of 2026-12-01. Epic 1 is planned in full; Epics 2 to 5 are outlines, refined when their phase begins.

## Requirements Inventory

### Functional Requirements

FR1: She wakes on the wake word "Chandramukhi" and answers with a short old-radio crackle.
FR2: She starts listening on a 1-second long-press on the screen.
FR3: She understands English, Hindi, German and Tamil and answers in the language set in Settings.
FR4: She carries out by voice any control a knob or touch can do.
FR5: The voice panel shows listening, thinking and speaking.
FR6: One personality; humour, anger, chattiness, pace and storytelling follow the Personality settings, up to the extremes (Anger 100% screams and curses, Humour 80% jokes and laughs); "tone it down" returns her to normal.
FR7: Music ducks while she listens or speaks.
FR8: Music (Spotify): one album suggestion; yes / tell me about it / no / you decide. Parameters Artist, Era, Genre.
FR9: Artist dial holds about 15 favourite and recent artists, combined entries ("Mariah + Whitney") and Any.
FR10: My Music plays songs stored on the radio without internet. Parameters Artist, Album, Era, Genre.
FR11: Local library in its own partition, filled over Wi-Fi, indexed automatically.
FR12: Radio plays local FM and DAB+. Parameters Station, Band, Favourites.
FR13: Internet Radio plays or suggests world stations. Parameters Station, Country, Genre, Favourites.
FR14: News gives spoken briefings on any topic from live sources; "next story". Parameters Topic, Region, Length, Depth, Time, Source.
FR15: Pomodoro runs work/break rounds; she speaks only at boundaries. Parameters Work, Break, Long break, Rounds, Sound, Voice.
FR16: Settings: Bass, Treble, Brightness, Night dimming, Sleep timer, Alarm, Idle animation, Wake word, Language; playback continues.
FR17: Personality: Humour, Anger, Chattiness, Pace, Storytelling, 0–100% in steps of 10, by knob or voice; her face takes the centre while a value changes; playback continues.
FR18: Each mode remembers its parameter values.
FR19: Four knobs: centre mode, left parameter, right value, side volume.
FR20: All knobs motorized; voice changes turn them in the order mode, parameter, value.
FR21: Knobs click at each value and stop at range ends.
FR22: A hand always overpowers a turning knob; she yields silently.
FR23: In Pomodoro the value knob turns back as time runs down.
FR24: The parameter knob returns to the first parameter after a few seconds idle.
FR25: Screen follows the prototype: she fills the screen at home; when something plays she moves to the top left and four tapes run across the bottom.
FR26: Screen moves in step with the knobs.
FR27: Touch: drag a tape, tap pause/play, tap a value to jump, long-press to listen, hidden corner for setup; no swiping, no lists.
FR28: After a while with nothing changed, the tapes slide away and she rests full-screen; blinks and drifts against burn-in; dims at night.
FR35: Replaced by FR36 to FR43.
FR29: One coaxial speaker, woofer and tweeter on separate amplifier channels.
FR30: Volume, bass and treble set in software without gaps.
FR31: Loudness: bass lifted slightly at low volume.
FR32: Cabinet cleaned, sanded, polished; original knob caps kept.
FR33: Screen flush in the front panel below the grille.
FR34: Everything inside the cabinet; one power cable out the back.
FR36: An illustrated Chandramukhi, drawn in layers, lives on the screen.
FR37: Five states (idle, listening, thinking, speaking, music) set her eyes and head.
FR38: One mood at a time from a fixed set, chosen by Claude with every reply.
FR39: Difficult moods: at least annoyed, angry and furious.
FR40: She has faces and movement for each kind of song.
FR41: A new look every day.
FR42: Festival, family-day and seasonal looks.
FR43: She changes clothes on request.
FR44: A paired phone, tablet or laptop can play through her over Bluetooth; newest source wins.
FR45: Pairing only in a two-minute window; known devices reconnect by themselves.

### NonFunctional Requirements

NFR1: Claude spend under €60 a month; logged per day.
NFR2: End of speech to first word under 3 s (commands), under 8 s (news); knob and touch effect within 100 ms.
NFR3: Offline: My Music, Radio, Bluetooth, Pomodoro work by knobs and touch; she says once that she cannot hear requests.
NFR4: Only audio after wake word or long-press leaves the house (architecture tightens this: no audio leaves at all); physical mic mute.
NFR5: Starts by herself after power loss, ready within 60 s; one failing part does not stop the rest.
NFR6: No audible fan noise; Pi within safe temperature in the closed cabinet.
NFR7: 12 V supply only, no mains inside the cabinet; a 5 A fuse is highly recommended.
NFR8: No screen element still for more than a few minutes.

### Additional Requirements

- Single state owner: only the core reducer mutates state; every input is an Intent (AD-1, AD-2).
- Modes are plugins with a declared parameter catalogue; first parameter is default (AD-3).
- JSON envelope `{t, v, ...}`: WebSocket to UI, newline-delimited serial to knob boards (AD-4).
- One audio path: sources → ALSA loopback → CamillaDSP → DigiAMP+; only CamillaDSP sets volume, tone, loudness, ducking (AD-5).
- Knob feel in ESP32 SimpleFOC firmware; Pi sends feel profiles and targets; grab cancels motion in firmware (AD-6, AD-7).
- Speech local: openWakeWord, VAD, faster-whisper, Piper; only text to Claude (AD-8).
- Agent: Claude Messages API host-run tool loop, `claude-opus-5-5`, effort low, caching, refusal fallbacks; web search only for News (AD-9).
- Spend guard: warn at €60, refuse voice at €90 per month (AD-10).
- One SQLite store written only by core (AD-11).
- Every port has a fake; adapters chosen in config (AD-12).
- Each external program its own systemd unit; failures mark a mode unavailable (AD-13).
- UI is a Chromium kiosk web app, a pure view (AD-14).
- USB: mic, SDR and touch, straight into the Pi; both knob boards on GPIO serial ports (GPIO14/15 and GPIO4/5); udev names (AD-15).
- One 12 V supply (5 A fuse highly recommended) for the DigiAMP+ (which powers the Pi) and the knob boards; external 5 V for the screen if needed; USB hub only if low voltage appears (AD-16).
- Bluetooth receives only, through BlueALSA into the one audio path (AD-17).
- Every component is controlled through plain Python functions in `chandra/hardware/`, shown by scripts in `demo/` and listed in `documents/wiki/`; later code and Claude's tools build on them (AD-18).
- No starter template; Story 1.1 sets up the OS and the repository skeleton.

### UX Design Requirements

The screen follows Kamal's prototype (`https://claude.ai/artifact/NHKnD78MGc4r9Lwkjf9CBg`). It replaces the earlier row-and-needle design, so the old UX-DR list is withdrawn. New UX requirements are written at the start of Epic 3, once the menus are settled.

### FR Coverage Map

FR1: Epic 4
FR2: Epic 4
FR3: Epic 4
FR4: Epic 4
FR5: Epic 4
FR6: Epic 5
FR7: Epic 4
FR8: Epic 3 (mode), Epic 4 (suggestion)
FR9: Epic 3 (dial), Epic 4 (combined)
FR10: Epic 3
FR11: Epic 3
FR12: Epic 1 (reception), Epic 3
FR13: Epic 3, Epic 4 (suggestion)
FR14: Epic 4
FR15: Epic 3
FR16: Epic 3
FR17: Epic 5
FR18: Epic 3
FR19: Epic 1
FR20: Epic 1 (motors), Epic 4 (voice order)
FR21: Epic 1
FR22: Epic 1
FR23: Epic 3
FR24: Epic 3
FR25: Epic 3
FR26: Epic 3
FR27: Epic 3
FR28: Epic 3
FR29: Epic 1
FR30: Epic 1
FR31: Epic 1
FR32: Epic 2
FR33: Epic 2
FR34: Epic 2
FR36: Epic 5
FR37: Epic 5
FR38: Epic 5
FR39: Epic 5
FR40: Epic 5
FR41: Epic 5
FR42: Epic 5
FR43: Epic 5
FR44: Epic 1, Epic 3 (as a source)
FR45: Epic 1

## Epic List

### Epic 1: On the Table — Every Component Works
Phase 1. Every component is connected, powered and working as expected on the table, outside the radio. Each story adds one component to the parts already running.
**FRs covered:** FR12 (reception), FR19, FR20 (motors), FR21, FR22, FR29, FR30, FR31, FR44, FR45

### Epic 2: Into the Radio — Restore, Cut, Print, Mount
Phase 2. The cabinet is restored, the screen slot cut, the holders 3D-printed, and every component from Epic 1 mounted inside. *Outline: refined with Kamal when the phase begins.*
**FRs covered:** FR32, FR33, FR34

### Epic 3: The Radio Software — Modes, Screen and Knobs
Phase 3, first half. The core service joins the components into one radio that works by knobs and touch. *Outline: refined when the phase begins; waits for Kamal's menu decisions (PRD section 8).*
**FRs covered:** FR8 (mode), FR9 (dial), FR10, FR11, FR12, FR13, FR15, FR16, FR18, FR23, FR24, FR25, FR26, FR27, FR28, FR44 (as a source)

### Epic 4: The Voice Agent — She Listens and Answers
Phase 3, second half. She wakes on her name, understands four languages, suggests music, briefs the news, moves her knobs as she acts and stays within the monthly Claude budget. *Outline: refined when the phase begins.*
**FRs covered:** FR1, FR2, FR3, FR4, FR5, FR7, FR8 (suggestion), FR9 (combined), FR13 (suggestion), FR14, FR20 (voice order)

### Epic 5: Her Personality
Phase 4. She becomes a character: her face, moods, wardrobe and way of speaking. *Outline: refined when the phase begins.*
**FRs covered:** FR6, FR17, FR36, FR37, FR38, FR39, FR40, FR41, FR42, FR43

## Epic 1: On the Table — Every Component Works

Phase 1. Every component is connected, powered and working as expected on the table, outside the radio. Each story adds one component to the parts already running.

The result is a Python hardware layer: one function for each thing a component can do, with demo scripts on top. Phase 3 connects these functions to the AI.

**Epic milestone: All components working together on the table.** Every part is connected, powered and controlled from Python, ready to move into the radio.

**For every story in this epic:** the component is controlled only through functions in `chandra/hardware/`; its demo script in `demo/` works; its functions are documented in `documents/wiki/`; everything added before still works; its current draw is written down; the Pi reports no low voltage (`vcgencmd get_throttled`); and the build log entry (blog style, with photos) is in `documents/build-log/`.

### Story 1.1: Raspberry Pi 5

**Milestone: Raspberry Pi up and running.**

As Kamal,
I want the Raspberry Pi 5 running with its cooler and card,
So that she has a brain the other parts can connect to.

**Acceptance Criteria:**

**Given** the Pi 5, the active cooler, a card of 64 GB or more and a USB-C supply, used only until Story 1.4
**When** the Pi is set up
**Then** it runs Raspberry Pi OS Trixie 64-bit, without a desktop, and is reachable over SSH on the home network
**And** the card has separate system and data partitions
**And** under ten minutes of full load it does not throttle

**Given** a fresh repository
**When** the skeleton is laid out
**Then** `chandra/hardware/`, `demo/`, `deploy/`, `firmware/` and `tests/` exist, the first commit is made, and no password or key is in git

**Given** the hardware layer
**When** `demo/system.py` runs
**Then** it shows the component working using only these functions: `system.status`, `system.restart`, `system.shutdown`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.2: AMOLED touch screen

**Milestone: Touch screen working.**

As Kamal,
I want the AMOLED screen showing a page and reacting to my finger,
So that the interface has a working display.

**Acceptance Criteria:**

**Given** the screen on HDMI and its touch cable plugged into the Pi, which still runs from its USB-C supply
**When** the Pi boots
**Then** Chromium opens a local test page full-screen at 1920 × 1080, with no cursor or desktop

**Given** low-voltage warnings, flicker, or a draw too high for the Pi
**When** the touch cable is split (data to the Pi, 5 V from an external supply only, ground to both)
**Then** the warnings stop and touch still works
**And** before connecting it, the multimeter confirms the external 5 V does not reach the Pi's USB port
**And** only if this fails, the screen runs without touch and the loss is recorded in the PRD

**Given** the test page
**When** I tap, hold and drag
**Then** each one shows at the right place without noticeable delay

**Given** the brightness controls
**When** brightness is changed from the Pi
**Then** it changes, or the log records that this screen cannot do it

**Given** the hardware layer
**When** `demo/screen.py` runs
**Then** it shows the component working using only these functions: `screen.show_page`, `screen.show_text`, `screen.set_brightness`, `screen.on`, `screen.off`, `screen.on_touch`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.3: 12 V power

**Milestone: 12 V power connected and tested.**

As Kamal,
I want one 12 V supply shared through the splitter,
So that every later part gets safe, steady power from the same place.

**Acceptance Criteria:**

**Given** the 12 V supply and the screw-terminal splitter, with nothing else connected
**When** it is switched on
**Then** the multimeter shows 12 V on every output, within 5 %, with the right polarity
**And** **highly recommended:** a 5 A fuse between supply and splitter; without it, the supply is unplugged from the wall whenever nobody is there
**And** its build log entry is written

### Story 1.4: Amplifier and speaker

**Milestone: First song played through the speaker.**

As Kamal,
I want the DigiAMP+ powering the Pi and playing through the coaxial speaker,
So that she has her voice, and every sound goes through one place for volume, bass and treble.

**Acceptance Criteria:**

**Given** the Pi is shut down and its USB-C supply is unplugged for good
**When** the DigiAMP+ is fitted and 12 V is connected, with no speaker yet
**Then** the Pi boots from it with no low-voltage warning, also with the screen connected
**And** the amplifier shows up as a sound card after every reboot

**Given** the speaker connected with the power off, the capacitor in series with the tweeter, and the crossover loaded before any sound is played
**When** test tones play at low volume
**Then** low tones come from the woofer and high tones from the tweeter (FR29)

**Given** a song playing into the ALSA loopback
**When** volume, bass and treble are changed
**Then** the sound changes live without gaps or clicks (FR30)
**And** below 30 % volume the bass is lifted slightly (FR31)

**Given** the hardware layer
**When** `demo/sound.py` runs
**Then** it shows the component working using only these functions: `sound.is_ready`, `sound.mute`, `sound.unmute`, `sound.play_file`, `sound.play_tone`, `sound.pause`, `sound.resume`, `sound.stop`, `sound.set_volume`, `sound.set_bass`, `sound.set_treble`, `sound.duck`, `sound.status`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.5: Bluetooth speaker

**Milestone: Phone connected over Bluetooth.**

As Kamal,
I want to play music from my phone through her over Bluetooth,
So that she already works as a speaker, with nothing but the parts on the table.

**Acceptance Criteria:**

**Given** a command opens the two-minute pairing window
**When** I look for Bluetooth devices on my phone
**Then** "Chandramukhi" appears and pairs
**And** after the window closes, a device that was never paired can neither find her nor connect (FR45)

**Given** my paired phone
**When** I play a song
**Then** it comes out of the speaker through CamillaDSP, so her bass and treble apply, and the phone's volume slider works (FR44)
**And** it plays for 30 minutes without dropouts while SSH over Wi-Fi stays usable

**Given** the phone went out of range, or the Pi rebooted
**When** the phone is back
**Then** it reconnects without pairing again

**Given** the hardware layer
**When** `demo/bluetooth.py` runs
**Then** it shows the component working using only these functions: `bluetooth.open_pairing`, `bluetooth.close_pairing`, `bluetooth.devices`, `bluetooth.forget`, `bluetooth.play`, `bluetooth.pause`, `bluetooth.next`, `bluetooth.status`, `bluetooth.on_change`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.6: ReSpeaker microphone

**Milestone: Voice recorded clearly from 3 metres.**

As Kamal,
I want the ReSpeaker XVF3800 hearing me across the room,
So that the voice agent later starts from a proven ear.

**Acceptance Criteria:**

**Given** the microphone plugged into the Pi
**When** the Pi boots
**Then** it is listed as a recording device every time

**Given** her speaker playing music at normal volume, with the played sound also sent to the microphone as its echo reference
**When** I speak from 3 metres
**Then** my words are clear in the recording and the music is clearly quieter than without echo removal
**And** both recordings are kept to compare with later, once she is in the cabinet

**Given** the hardware layer
**When** `demo/microphone.py` runs
**Then** it shows the component working using only these functions: `microphone.record`, `microphone.level`, `microphone.stream`, `microphone.status`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.7: FM and DAB+ receiver

**Milestone: Live FM and DAB+ stations received.**

As Kamal,
I want the RTL-SDR stick playing local stations,
So that she is still a real radio.

**Acceptance Criteria:**

**Given** the stick on a short extension cable from the Pi, with its antenna
**When** a scan runs
**Then** the FM and DAB+ stations that can be received here are listed with their signal strength

**Given** that list
**When** one FM and one DAB+ station are chosen
**Then** each plays clearly through her speaker for ten minutes (FR12)
**And** the log records whether the screen or a power supply causes interference

**Given** the hardware layer
**When** `demo/tuner.py` runs
**Then** it shows the component working using only these functions: `tuner.scan`, `tuner.stations`, `tuner.play`, `tuner.stop`, `tuner.now_playing`, `tuner.status`
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.8: First motorized knob

**Milestone: First knob turning by itself.**

As Kamal,
I want one MKS 2804 motor with its AS5600 sensor running on an ESP32 board,
So that I can feel a living knob before building the others.

**Acceptance Criteria:**

**Given** one motor on board A, powered from the 12 V rail, with J1 wired to the Pi's GPIO14/15 and a shared ground
**When** I turn it by hand
**Then** it clicks clearly at each step and stops firmly at both ends (FR21)
**And** the number of steps and the end stops can be changed from the Pi

**Given** a target sent from the Pi
**When** the knob turns by itself
**Then** it arrives smoothly with limited force (FR20)
**And** if I hold it, it gives way within 50 ms, without a sound (FR22)

**Given** the hardware layer
**When** `demo/knobs.py` runs
**Then** it shows the component working using only these functions: `knobs.configure`, `knobs.turn_to`, `knobs.position`, `knobs.stop`, `knobs.on_turn`, `knobs.on_grab`, `knobs.status`, proven on one knob
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.9: All motorized knobs

**Milestone: All three knobs controlled from Python.**

As Kamal,
I want all three knobs running, two on board A and one on board B,
So that every knob I have is proven. (Whether a fourth, for volume, is added is decided with the menus.)

**Acceptance Criteria:**

**Given** board A on GPIO14/15, board B on GPIO4/5, the pins reachable with the DigiAMP+ fitted, and each sensor on its own I2C bus
**When** the Pi boots
**Then** both boards answer under their own fixed names after every reboot, and the amplifier still plays

**Given** all three knobs
**When** each is turned by hand and then by the Pi
**Then** each behaves like the first one, and turning one does not disturb the others (FR19)
**And** with all three moving at once the 12 V rail stays within 5 % and the motors do not get too hot to touch

**Given** the hardware layer
**When** `demo/knobs.py` runs
**Then** it shows the component working using only these functions: the same `knobs` functions, now for knobs 1, 2 and 3
**And** each one is marked "works" in `documents/wiki/`, with an example
**And** its build log entry is written

### Story 1.10: Everything together

**Milestone: Two-hour test passed with everything running.**

As Kamal,
I want every part running at the same time,
So that I know she works before I put her in the cabinet.

**Acceptance Criteria:**

**Given** all parts from Stories 1.1 to 1.9 connected
**When** they run together for two hours: music from the phone and the radio in turn, the screen on, the microphone recording, the knobs moving
**Then** nothing disconnects, the Pi reports no low voltage and no throttling, and the sound has no hum, clicks or dropouts

**Given** that run
**When** current is measured on the 12 V rail
**Then** normal and highest current are written down, with at least 30 % of the supply's rating left over

**Given** the power is cut and restored
**When** the Pi has booted
**Then** every part is found again without any manual step

**Given** `demo/all.py`
**When** it runs
**Then** it shows every component in one short sequence, using only the hardware functions: a greeting on the screen, a song with changing volume and bass, Bluetooth, a radio station, a recording played back, and the knobs turning
**And** every function in `documents/wiki/` is marked "works"

**Given** the finished table set-up
**When** it is documented
**Then** a wiring diagram and photos exist, good enough to rebuild it inside the cabinet
**And** its build log entry is written

## Epic 2: Into the Radio — Restore, Cut, Print, Mount

Phase 2. The cabinet is restored, the screen slot cut, the holders 3D-printed, and every component from Epic 1 mounted inside. *Outline: refined with Kamal when the phase begins.*

### Story 2.1: Empty, document and measure the radio

As Kamal,
I want the old insides removed, shelved and photographed, and every inside dimension measured,
So that the restoration and the fit-out start from facts.

**Acceptance Criteria:**

**Given** the radio as bought
**When** the back is opened and the tubes, speaker, chassis and dial are removed
**Then** each part is labelled, photographed and stored
**And** the type plate is read and the true model and year recorded in the docs (1932 vs 1934, M27A or not)

**Given** the empty cabinet
**When** it is measured
**Then** the depth behind the front panel, the knob shaft positions and spacing, the speaker opening and the back opening are recorded in the materials list

### Story 2.2: Clean, sand and polish the cabinet

As Kamal,
I want the wooden cabinet cleaned, sanded and polished,
So that she looks like a treasured 1930s radio on camera.

**Acceptance Criteria:**

**Given** the empty cabinet
**When** it is cleaned and sanded through 120, 180, 240 and 320 grit, avoiding the veneer edges
**Then** the finish is applied in the chosen tone (natural or darker walnut, decided before starting) (FR32)
**And** the original knob caps are cleaned and kept

### Story 2.3: Cut the screen opening

As Kamal,
I want an opening in the front panel that lets the 5.5" screen sit flush below the grille,
So that the screen looks built in, as in the target photo.

**Acceptance Criteria:**

**Given** the screen's real outline and a paper or 3D-printed template
**When** the opening is practised on waste wood and then cut with the rotary tool (or by the carpenter)
**Then** the opening matches the template within 1 mm, with a rebate at the back for the screen
**And** a black printed bezel or insert is fitted if the edge is not clean (FR33)

### Story 2.4: Grille cloth and speaker baffle

As Kamal,
I want the grille cloth renewed or cleaned and a baffle ready for the new speaker,
So that she sounds good and hides the microphone.

**Acceptance Criteria:**

**Given** the measured speaker opening
**When** the baffle is made for the 15 cm coaxial speaker
**Then** the speaker sits behind the grille without rattles
**And** the cloth lets sound through and leaves room for the microphone behind it

### Story 2.5: 3D-printed parts

*Defined with Kamal at the start of Phase 2, from the measurements in Story 2.1.*

As Kamal,
I want the holders, bezel and adapters designed and 3D-printed,
So that every component has a firm place in the cabinet.

**Acceptance Criteria:**

**Given** the measurements and the parts proven in Epic 1
**When** the list of printed parts is agreed
**Then** each part has a drawing, a test print and a fit check against the real component

### Story 2.6: Shaft extensions and knob caps

As Kamal,
I want each motor coupled to an original knob cap through the original front holes,
So that the motors stay hidden and the knobs look untouched.

**Acceptance Criteria:**

**Given** the measured shaft positions from Story 2.1
**When** the printed adapters and shaft extensions are made
**Then** each cap fits its motor, turns without touching the wood and has no wobble
**And** the side volume knob is coupled the same way

### Story 2.7: Inner frame and layout

As Kamal,
I want a removable inner frame holding the Pi, amplifier, knob boards and motors,
So that everything can be lifted out for repairs.

**Acceptance Criteria:**

**Given** the measurements from Story 2.1
**When** the frame is designed and 3D-printed or cut
**Then** the motors line up with the front holes, the screen sits in its opening, and the frame comes out with four screws, and the knob boards' USB sockets can be reached for firmware updates
**And** nothing new is drilled through the outside of the cabinet except the screen opening

### Story 2.8: Screen, speaker and microphone mounted

As Kamal,
I want the screen flush in the front, the speaker on its baffle and the microphone behind the grille,
So that she looks and sounds finished.

**Acceptance Criteria:**

**Given** the frame in place
**When** the screen, speaker and microphone are mounted
**Then** the screen sits flush with the panel (FR33)
**And** a voice from 3 metres with music playing is recorded as clearly as on the table (Story 1.6)

### Story 2.9: Power, wiring and safety

As Kamal,
I want one 12 V cable entering through the old back opening, with tidy wiring inside,
So that she is safe and easy to service.

**Acceptance Criteria:**

**Given** the 12 V supply outside the cabinet
**When** it is wired through the DC socket and splitter (5 A fuse highly recommended)
**Then** the Pi, amplifier, knob boards and, through a 12 V to 5 V converter if needed, the screen are powered from it and no mains voltage is inside (NFR7, FR34)
**And** every cable is strain-relieved and labelled

### Story 2.10: Heat and noise check

As Kamal,
I want to know the cabinet stays cool and quiet under load,
So that she can play all day.

**Acceptance Criteria:**

**Given** the back closed
**When** she plays music for two hours with the Pi under a steady test load
**Then** the Pi stays below its throttling temperature
**And** the cooler fan cannot be heard at normal listening volume from 1 metre (NFR6)

### Story 2.11: Microphone mute

As Kamal,
I want a physical way to mute her microphone,
So that I know for certain she is not listening.

**Acceptance Criteria:**

**Given** the cabinet layout
**When** the mute control is chosen (hidden switch or other) and fitted
**Then** muting cuts the microphone input in hardware or before any software reads it (NFR4)
**And** the Pi can read whether it is muted, so the screen can show it later

## Epic 3: The Radio Software — Modes, Screen and Knobs

Phase 3, first half. The core service joins the components into one radio that works by knobs and touch. *Outline: refined when the phase begins; waits for Kamal's menu decisions (PRD section 8).*

### Story 3.1: Core service with state, intents and fakes

As Kamal,
I want a `chandra-core` service that holds the radio's state and accepts intents, with fake adapters for every port,
So that knobs, screen and voice can be added later without rewiring anything.

**Acceptance Criteria:**

**Given** the core is running with fake adapters
**When** a `set_mode`, `select_param` or `set_value` intent is submitted
**Then** only the reducer changes state and every subscriber receives one `state.changed` message
**And** state changes are saved to SQLite on the data partition and restored after restart

**Given** the systemd unit is installed
**When** the core crashes or the Pi reboots
**Then** systemd restarts it and it is ready within 60 seconds of power-on (NFR5)

### Story 3.2: Audio, volume and ducking in the core

As Kamal,
I want the core to control the sound chain built in Epic 1,
So that every source, knob and voice request shares one volume.

**Acceptance Criteria:**

**Given** the CamillaDSP set-up from Story 1.4
**When** volume, bass or treble changes in state
**Then** the `AudioOut` adapter applies it live without gaps or clicks
**And** a duck command lowers the music and restores it smoothly (FR7)

### Story 3.3: Knobs connected to the core

As Kamal,
I want the core's knob adapter to turn knob events into intents and state into knob targets,
So that the real knobs replace the keyboard fake.

**Acceptance Criteria:**

**Given** firmware that speaks the AD-4 message format, ignores unknown messages, and the real knob adapter selected in config
**When** I turn the mode, parameter, value or volume knob
**Then** the matching intent reaches the reducer within 100 ms (NFR2)
**And** when state changes from elsewhere, each knob gets its new feel profile and target

**Given** a board is unplugged
**When** the adapter loses it
**Then** the core keeps running, logs it and reconnects when it returns

### Story 3.4: My Music library on the card

As Kamal,
I want to drop songs into a shared folder from my laptop and have the radio index them,
So that my own music plays without the internet.

**Acceptance Criteria:**

**Given** a Wi-Fi shared folder on the data partition
**When** songs are copied in from the laptop
**Then** they are indexed by artist, album, year and genre into SQLite within a minute (FR11)
**And** a reinstall of the system partition leaves the songs and index untouched

**Given** an indexed library
**When** a `play` intent names an album
**Then** mpv plays it through the audio chain with no internet connection (FR10)

### Story 3.5: FM and DAB+ as a source

As Kamal,
I want the receiver from Story 1.7 tuned by the core,
So that stations can be chosen by knob, touch and voice.

**Acceptance Criteria:**

**Given** a band scan started from the core
**When** it finishes
**Then** stations are stored with names and signal strength, and tuning to one plays it within 3 seconds (FR12)
**And** when a station's now-playing text changes, state carries the new text

### Story 3.6: Internet radio playback

As Kamal,
I want to play stations from a world directory,
So that I can hear radio from India and anywhere else.

**Acceptance Criteria:**

**Given** a station directory (radio-browser) query by country or genre
**When** a station is chosen
**Then** its stream plays through the audio chain and its name is in state (FR13)
**And** a dead stream is reported to state and skipped without stopping the core

### Story 3.7: Spotify Connect playback

As Kamal,
I want the radio to appear as a Spotify Connect speaker,
So that Spotify music plays through her.

**Acceptance Criteria:**

**Given** librespot runs as its own systemd unit with my Premium account
**When** I pick "Chandramukhi" in the Spotify app
**Then** music plays through the audio chain at fixed gain, with volume left to CamillaDSP
**And** if librespot fails, the Music mode is marked unavailable and other sources keep working (NFR5)

**Given** the Spotify developer terms at the time
**When** search and playback by artist or album are tested from code
**Then** the result (works / limited / blocked) is recorded in the architecture memlog for Epic 4

### Story 3.8: Bluetooth as a source

As Kamal,
I want music from my phone to behave like any other source,
So that it never fights with what she is already playing.

**Acceptance Criteria:**

**Given** another source is playing
**When** my phone starts a song
**Then** the other source pauses and state shows Bluetooth, with song and artist if the phone sends them (FR44)
**And** starting another source pauses the phone

**Given** the phone is playing
**When** I move its volume slider or turn her volume knob
**Then** both change the one volume in state (AD-5, AD-17)

**Given** Kamal's menu decision on Bluetooth
**When** the pairing window is opened from the screen or by a knob
**Then** it stays open for two minutes and shows the time left (FR45)

### Story 3.9: Screen layout from the prototype

As Kamal,
I want the UI to draw the screen as in my prototype,
So that the radio looks exactly as designed.

**Acceptance Criteria:**

**Given** a state message
**When** the UI renders
**Then** it shows the home view, the playing view and the four tapes as in the prototype (FR25), with a still picture of her until Epic 5
**And** the voice panel can show listening, thinking and speaking (FR5)

### Story 3.10: Mode registry and parameter catalogue

As Kamal,
I want each mode to declare its parameters and values in one catalogue,
So that UI, knobs and agent all see the same options.

**Acceptance Criteria:**

**Given** the `Mode` port
**When** the modes register
**Then** each lists its parameters in the order from the features doc, first one default, values with stable ids
**And** a mode whose source is down shows as unavailable on the ribbon

### Story 3.11: Knobs and screen move together

As Kamal,
I want turning a knob to move the matching screen row at once, and the screen to follow knob targets,
So that knobs and screen never disagree.

**Acceptance Criteria:**

**Given** the knobs and the UI connected
**When** I turn the centre, left or right knob
**Then** the mode ribbon, active row or needle moves within 100 ms (FR26)
**And** after a few seconds untouched, the parameter knob and active row return to the first parameter (FR24)

### Story 3.12: Touch gestures

As Kamal,
I want tap, tap-on-value, long-press and the hidden setup corner,
So that I can use her without knobs or voice.

**Acceptance Criteria:**

**Given** the UI
**When** I tap, tap a value, long-press 1 s, or hold the corner 5 s
**Then** playback pauses or plays, the value jumps and the knobs follow, listening is requested, or the Wi-Fi setup page opens (FR27)
**And** swipes do nothing

### Story 3.13: My Music, Radio and Internet Radio modes

As Kamal,
I want these three modes complete with their parameters and content areas,
So that I can play my songs and any station by hand.

**Acceptance Criteria:**

**Given** the sources from Stories 3.4 to 3.6
**When** I choose a value on any parameter
**Then** the right song, album or station plays and the content area shows it as designed (FR10, FR12, FR13)
**And** My Music and Radio work with the internet disconnected (NFR3)

### Story 3.14: Music mode and artist dial

As Kamal,
I want Music mode with Artist, Era and Genre, and an artist dial of my favourites and recent artists,
So that Spotify is reachable by hand.

**Acceptance Criteria:**

**Given** Spotify playback from Story 3.7
**When** I turn to an artist and era
**Then** she plays a matching album and shows now playing (FR8)
**And** the artist dial holds at most about 15 entries plus Any, ordered favourites first (FR9)

### Story 3.15: Pomodoro mode

As Kamal,
I want focus sessions with breaks and rounds, and the value knob slowly turning back as time runs,
So that she keeps time like a wind-up timer.

**Acceptance Criteria:**

**Given** Work 25, Break 5, Rounds 4, Sound Rain
**When** a session starts
**Then** the countdown, round and sound show as designed and the sound plays (FR15)
**And** the value knob turns back in step with the remaining time, and a hand on it pauses the session (FR23)

**Given** a boundary is reached
**When** work or break ends
**Then** a chime plays (her spoken line comes in Epic 5)

### Story 3.16: Settings mode

As Kamal,
I want Settings to change values while the music keeps playing,
So that I can hear the change live.

**Acceptance Criteria:**

**Given** music playing
**When** I switch to Settings and change Bass or Treble
**Then** the sound changes at once and the music never stops (FR16)
**And** Brightness, Night dimming, Sleep timer, Alarm, Idle animation, Wake word and Language are stored and applied where they already have an effect

### Story 3.17: Remembered values per mode

As Kamal,
I want each mode to come back as I left it,
So that I do not have to set it again.

**Acceptance Criteria:**

**Given** a mode with changed values
**When** I switch away and back, or the radio restarts
**Then** every parameter has the value I left (FR18)

### Story 3.18: Idle state and burn-in care

As Kamal,
I want her screen to rest beautifully when nothing plays,
So that she looks alive and the AMOLED lasts.

**Acceptance Criteria:**

**Given** nothing has played for a set time
**When** she goes idle
**Then** the tapes slide away and she fills the screen, resting (FR28)
**And** no element stays still for more than a few minutes, and the screen dims at the night-dimming time (NFR8)

**Given** idle
**When** a knob is touched or the screen tapped
**Then** the full UI returns at once

### Story 3.19: Power-cut recovery

As Kamal,
I want her to come back by herself after a power cut,
So that she is always ready.

**Acceptance Criteria:**

**Given** she is playing
**When** the power is cut and restored
**Then** she is ready within 60 seconds in the mode she was last in, with knobs moved to match (NFR5)

## Epic 4: The Voice Agent — She Listens and Answers

Phase 3, second half. She wakes on her name, understands four languages, suggests music, briefs the news, moves her knobs as she acts and stays within the monthly Claude budget. *Outline: refined when the phase begins.*

### Story 4.1: Wake word

As Kamal,
I want her to recognise the name "Chandramukhi" across the room, even with music playing,
So that I can call her without touching anything (FR1).

**Acceptance Criteria:**

**Given** a custom openWakeWord "Chandramukhi" model
**When** I say her name from 3 metres with music at normal volume
**Then** the wake event fires at least 9 times out of 10
**And** false wakes stay below one per hour of music and talk

**Given** a wake event
**When** it fires
**Then** the core plays the old-radio crackle and marks the voice state "listening" (agent not yet connected)

### Story 4.2: Speech in: from wake word to text

As Kamal,
I want what I say after her name turned into text on the Pi,
So that requests reach her brain without audio leaving the house.

**Acceptance Criteria:**

**Given** a wake word or long-press (FR1, FR2)
**When** I speak and stop
**Then** voice activity detection ends the turn and faster-whisper returns the text in the Settings language (FR3)
**And** the voice panel shows listening and music is ducked (FR5, FR7)

**Given** the benchmark set of 20 phrases in each language
**When** STT models are compared
**Then** the chosen model and its end-of-speech-to-text time are recorded (closes the Deferred STT item)

### Story 4.3: Speech out: her voice

As Kamal,
I want her replies spoken by a local voice in the chosen language,
So that she has one recognisable voice.

**Acceptance Criteria:**

**Given** reply text
**When** Piper speaks it
**Then** the first audio starts within 1 second, music stays ducked until she finishes, and the voice panel shows speaking (FR5, FR7)
**And** a voice is chosen for English, German and Hindi, and the Tamil voice source is decided or Tamil falls back to English with a note

### Story 4.4: Claude agent with intent tools

As Kamal,
I want her brain to be Claude with tools for every intent and for reading state,
So that anything a knob can do, I can ask for (FR4).

**Acceptance Criteria:**

**Given** the agent using `claude-opus-5-5`, effort low, prompt caching and refusal fallbacks
**When** I say "radio", "a little softer" or "more bass"
**Then** the matching intents are emitted and her reply is spoken
**And** end of speech to first spoken word is under 3 seconds for such commands (NFR2), with the thinking indicator shown meanwhile

**Given** the hardware functions from Epic 1
**When** Claude acts
**Then** its tools emit intents, and the core's adapters call the functions; Claude never calls a hardware function directly (AD-18)

**Given** the agent's tool list
**When** it is inspected
**Then** it holds only intent tools and `read_state` — no shell, no files

### Story 4.5: Spend guard

As Kamal,
I want every Claude call costed and capped,
So that she never runs past my €100 credit.

**Acceptance Criteria:**

**Given** each call's token use
**When** it is logged
**Then** daily and monthly spend are in SQLite and visible on the setup page (NFR1)
**And** above €60 in a month she mentions it once; above €90 voice requests are declined politely while knobs and touch keep working

### Story 4.6: Knobs move as she acts

As Kamal,
I want her knobs to turn in order — mode, then parameter, then value — when she acts by voice,
So that I see her hands at work.

**Acceptance Criteria:**

**Given** "play some 90s Hindi"
**When** she acts
**Then** the mode knob turns to Music, the parameter knob to Era, the value knob to 1990s, then Genre/Hindi, and the screen moves in step (FR20, FR26)
**And** if I grab a knob mid-move, she stops moving it and keeps the value my hand sets (FR22)

### Story 4.7: One-album suggestions in Music

As Kamal,
I want her to offer one album at a time and respond to yes, no, tell me about it and you decide,
So that I get music without browsing.

**Acceptance Criteria:**

**Given** "play something by Mariah Carey"
**When** she answers
**Then** she offers exactly one album with its year and waits (FR8)
**And** "yes" plays it, "tell me about it" gives its story, "no" offers one other, "you decide" picks and plays

**Given** "Mariah and Whitney"
**When** she acts
**Then** a combined "Mariah + Whitney" entry appears on the artist dial and mixes both (FR9)

### Story 4.8: News briefings from live sources

As Kamal,
I want to ask about any country, topic or match and hear a short briefing,
So that I get the news without opening a feed.

**Acceptance Criteria:**

**Given** "what is happening in India vs New Zealand"
**When** she uses web search
**Then** she speaks a briefing of the set Length and Depth from current sources, and the content area shows the topic and story dots (FR14)
**And** the first word comes within 8 seconds (NFR2), and "next story" moves on

### Story 4.9: Internet radio suggestions

As Kamal,
I want to ask for a kind of station and have her suggest one,
So that I discover radio by ear.

**Acceptance Criteria:**

**Given** "suggest something calm from Japan"
**When** she answers
**Then** she names one station, plays it on yes, and the knobs move to it (FR13)

### Story 4.10: Offline and failure behaviour

As Kamal,
I want her to handle no internet and failed calls gracefully,
So that she never leaves me guessing.

**Acceptance Criteria:**

**Given** no internet
**When** I say her name
**Then** she says once, in her own voice, that she cannot hear requests right now, and knobs and touch keep working (NFR3)

**Given** a Claude error or refusal
**When** it happens
**Then** she says a short apology and the state is unchanged

## Epic 5: Her Personality

Phase 4. She becomes a character: her face, moods, wardrobe and way of speaking. *Outline: refined when the phase begins.*

### Story 5.1: Her living portrait

As Kamal,
I want the illustrated Chandramukhi moving on the screen,
So that she looks alive.

**Acceptance Criteria:**

**Given** the layered drawing from the prototype
**When** she is idle, listening, thinking, speaking or playing music
**Then** eyes, head and mouth follow the five states (FR36, FR37)
**And** nothing stays still long enough to burn in (NFR8)

### Story 5.2: Her moods

As Kamal,
I want her face to show what she feels,
So that people see her personality as well as hear it.

**Acceptance Criteria:**

**Given** the fixed set of moods, including annoyed, angry and furious
**When** the agent picks one with a reply
**Then** her face changes to it (FR38, FR39)
**And** a mood outside the set is ignored

### Story 5.3: Moving with the music

As Kamal,
I want her to nod, sway and sing along,
So that she enjoys the music with me.

**Acceptance Criteria:**

**Given** a song with a known style and tempo
**When** it plays
**Then** she uses that style's faces for verse and chorus and moves to the tempo (FR40)
**And** she does not repeat the same sequence exactly

### Story 5.4: Her wardrobe

As Kamal,
I want a new look every day, for festivals, and when I ask,
So that she is never the same two days running.

**Acceptance Criteria:**

**Given** the wardrobe from the prototype
**When** a new day starts, a festival or family day arrives, or I ask for something to wear
**Then** she changes to a fitting look (FR41, FR42, FR43)
**And** she refuses what is not in her wardrobe

### Story 5.5: Personality dials

As Kamal,
I want to set her personality by knob, touch or voice,
So that I can tune how she behaves and see it at once.

**Acceptance Criteria:**

**Given** Personality mode
**When** I change Humour, Anger, Chattiness, Pace or Storytelling (0–100% in steps of 10)
**Then** the values are stored and used by the agent, and the music keeps playing (FR17)
**And** her face moves to the centre of the screen and shows the matching mood while the value changes

### Story 5.6: Her manner of speaking

As Kamal,
I want her humour, chattiness, pace and storytelling to follow the Personality settings, and her Pomodoro lines spoken at boundaries,
So that she feels like one consistent character.

**Acceptance Criteria:**

**Given** Humour 30% and Chattiness 50%
**When** she replies
**Then** her wording follows those settings, and changes when they change (FR6, FR17)

**Given** the demo: "set your anger to 100%"
**When** she answers
**Then** the Anger knob turns to 100%, her face turns furious and she screams and curses, with every swear word bleeped in the audio (FR6, FR39)
**And** on "okay, okay, tone it down" Anger goes back to 0%, the knob turns back, and her face and voice return to normal

**Given** "make your humour 80%"
**When** she answers
**Then** she tells a short joke and laughs, and her face laughs with her
**And** at each Pomodoro boundary she says one short line only if the Pomodoro Voice setting allows (FR15)
