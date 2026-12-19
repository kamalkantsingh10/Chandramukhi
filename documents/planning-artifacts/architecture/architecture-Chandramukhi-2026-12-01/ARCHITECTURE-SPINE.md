---
name: 'Chandramukhi'
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: 'hexagonal core with a single state owner (reducer + ports and adapters)'
scope: 'All Chandramukhi software and firmware: Pi core service, screen UI, knob firmware, audio chain, Bluetooth, bench build, voice pipeline, Claude agent'
status: final
created: '2026-12-01'
updated: '2026-12-19'
binds: [FR1-FR34, FR36-FR45, NFR1-NFR8]
sources:
  - documents/planning-artifacts/prds/prd-Chandramukhi-2026-12-01/prd.md
  - documents/planning-artifacts/chandramukhi-features.md
  - https://claude.ai/artifact/NHKnD78MGc4r9Lwkjf9CBg
companions: []
---

# Architecture Spine — Chandramukhi

## Design Paradigm

**Hexagonal core with a single state owner.** One Python asyncio process, `chandra-core`, holds the only copy of the radio's state. Every input (voice agent, knobs, touch) arrives as an **Intent**; one reducer applies it; every output (screen, knob positions, audio, speech) follows **state changes**. Hardware and services sit behind ports; each port has a real adapter and a fake.

| Layer | Package | Holds |
| --- | --- | --- |
| Domain | `chandra/core/` | `State`, `Intent`, reducer, mode registry, parameter catalogue |
| Modes | `chandra/modes/` | One plugin per mode (Music, MyMusic, Radio, NetRadio, News, Pomodoro, Settings, Personality) |
| Ports | `chandra/ports/` | Interfaces: `AudioOut`, `KnobBus`, `UiBus`, `SpeechIn`, `SpeechOut`, `Agent`, `Store`, sources |
| Adapters | `chandra/adapters/` | Real and fake implementations of each port |
| Hardware | `chandra/hardware/` | Plain functions per component; the only code that talks to devices (AD-18) |
| App | `chandra/app.py` | Wiring, supervision, config |

```mermaid
flowchart LR
  subgraph Inputs
    V[Voice agent]
    K[Knob boards]
    T[Touch / UI]
  end
  V -->|Intent| R
  K -->|Intent| R
  T -->|Intent| R
  R[Reducer<br/>single writer] --> S[(State)]
  S -->|change| UI[Screen UI]
  S -->|change| KP[Knob targets]
  S -->|change| AU[Audio chain]
  S -->|change| ST[(SQLite)]
```

Dependency direction:

```mermaid
flowchart TD
  app --> adapters
  app --> modes
  adapters --> ports
  adapters --> hardware
  demo --> hardware
  modes --> core
  modes --> ports
  ports --> core
```

`core` and `hardware` import nothing else from `chandra`. Adapters never import modes; modes never import adapters.

## Invariants & Rules

### AD-1 — One state owner

- **Binds:** all
- **Prevents:** screen, knobs and audio disagreeing about the mode or a value; two code paths changing the same thing.
- **Rule:** Only the reducer in `chandra/core` mutates `State`. Adapters and modes emit `Intent`s and react to state changes; they never hold their own copy of mode, parameter, value, volume or playback status.

### AD-2 — One intent vocabulary for every input

- **Binds:** FR4, FR19–FR27, agent tools
- **Prevents:** voice gaining powers the knobs lack, or knobs and touch encoding the same action differently.
- **Rule:** Knobs, touch and the agent produce the same `Intent` types (`set_mode`, `select_param`, `set_value`, `step_value`, `play`, `pause`, `next`, `set_volume`, `request`, ...). An agent tool is a thin wrapper that emits one or more intents. A new capability adds an intent first, then its inputs.

### AD-3 — Modes are plugins with a declared parameter catalogue

- **Binds:** FR8–FR18
- **Prevents:** each mode exposing parameters in its own way to UI, knobs and agent.
- **Rule:** Every mode implements the `Mode` port: `params()` returns an ordered list of parameters, each with an ordered list of values (static or supplied by the mode); `on_enter`, `on_exit`, `on_value`, and `content()` returning the content-area model. The first parameter is the default. Values are addressed by stable id, not display label.

### AD-4 — One message envelope across process boundaries

- **Binds:** UI ↔ core, knob boards ↔ core
- **Prevents:** ad-hoc formats between separately built ends.
- **Rule:** Every message is one JSON object `{"t": <type>, "v": <protocol version>, ...}`. UI uses a localhost WebSocket; knob boards use newline-delimited JSON over serial at 115200 baud. Unknown `t` is logged and ignored, never fatal.

### AD-5 — One audio path; CamillaDSP owns loudness

- **Binds:** FR7, FR29–FR31, FR44
- **Prevents:** sources fighting over volume; tone changes with gaps; loudness that ignores volume.
- **Rule:** Every source (librespot, mpv, SDR, Bluetooth, TTS, crackle) plays at fixed gain into one ALSA loopback that feeds CamillaDSP, then the DigiAMP+ (woofer and tweeter on separate channels). Volume, bass, treble, loudness and voice ducking are set only on CamillaDSP, only by the `AudioOut` adapter.

### AD-6 — Knob feel lives in firmware

- **Binds:** FR19–FR24, NFR2
- **Prevents:** jittery feel from closed-loop control over USB; a hand-safety rule that depends on Linux.
- **Rule:** Each ESP32 runs SimpleFOC and owns detents, end stops, motion and the torque cap. The Pi sends a **feel profile** per knob (number of detents, current index, end stops) and **target index** messages; firmware reports `index` changes and `grab` / `release`. A grab cancels any motion at once, in firmware.

### AD-7 — Knob order of motion

- **Binds:** FR20, FR26
- **Prevents:** knobs and screen moving in different orders when she acts by voice.
- **Rule:** A voice-driven change animates mode, then parameter, then value, one step at a time, driven by state changes. The UI animates from the same state changes, not on its own timer.

### AD-8 — Speech stays on the Pi

- **Binds:** FR1–FR3, FR5, NFR4
- **Prevents:** audio leaving the house; extra paid services.
- **Rule:** Wake word, voice activity detection, speech-to-text and text-to-speech run locally. Only text is sent to Claude. The microphone is opened for transcription only after the wake word or a long-press.

### AD-9 — The agent is a host-run tool loop on the Claude Messages API

- **Binds:** FR1–FR17, NFR1, NFR2
- **Prevents:** a second brain with its own state; unbounded cost.
- **Rule:** Model `claude-opus-5-5`, effort `low`, adaptive thinking, prompt caching on system prompt and tools, server-side refusal fallbacks. Tools are the intent tools (AD-2) plus `read_state`. Web search (`web_search_20260209`) is offered only for News requests. A conversation lasts one wake session and is not resumed.

### AD-10 — Spend guard

- **Binds:** NFR1, G4
- **Prevents:** running past the €100 credit.
- **Rule:** Every Claude call records its token use and cost in SQLite. Above €60 in a calendar month she says so once; above €90 voice requests are refused until the next month while knobs and touch keep working.

### AD-11 — One store, one writer

- **Binds:** FR9, FR11, FR18, NFR1
- **Prevents:** two owners of saved data.
- **Rule:** All saved data (parameter values per mode, favourites, artist dial, library index, usage log) lives in one SQLite file on the data partition, written only by `core` through the `Store` port.

### AD-12 — Every port has a fake

- **Binds:** all epics
- **Prevents:** an epic blocked on hardware from a later epic.
- **Rule:** Each port ships with a fake adapter (keyboard knobs, WAV-file microphone, silent SDR, console UI). Adapters are chosen in config. Tests run on fakes.

### AD-13 — Isolation of external programs

- **Binds:** NFR3, NFR5
- **Prevents:** one failing service stopping the radio.
- **Rule:** librespot, CamillaDSP, mpv, the SDR tools, the Bluetooth player (`bluealsa-aplay`) and the Chromium kiosk each run as their own systemd unit. Adapters supervise them; a failing source marks its mode unavailable, and the core keeps running. `chandra-core` restarts on failure and is ready within 60 seconds of power-on.

### AD-14 — The UI is a view

- **Binds:** FR25–FR28
- **Prevents:** logic duplicated in the browser.
- **Rule:** The screen is a local web app in Chromium kiosk mode. It renders the state it receives and sends intents; it holds no state beyond animation.

### AD-15 — Device and pin allocation

- **Binds:** hardware epics
- **Prevents:** two parts claiming one port or pin.
- **Rule:** USB carries only the microphone, RTL-SDR and screen touch, plugged straight into the Pi; one port stays free. Both knob boards use Pi serial ports over GPIO: board A on UART0 (GPIO14/15, overlay `uart0-pi5`), board B on UART2 (GPIO4/5, overlay `uart2-pi5`), each to the board's J1 connector (ESP32 GPIO16/17), TX to RX, with a shared ground; the 3.3 V pin of J1 stays unconnected. The serial console is off on these pins. The DigiAMP+ owns its I2S and I2C pins and GPIO22 (mute). udev rules name the ports `/dev/chandra-knobs-a` and `/dev/chandra-knobs-b`. The knob boards' own USB is used only to load firmware from the laptop.

### AD-16 — Heavy loads never draw from the Pi

- **Binds:** NFR7, Epic 1, Epic 2
- **Prevents:** brown-outs when every part runs at once; two supplies joined on one 5 V line.
- **Rule:** One 12 V rail (5 A fuse highly recommended between supply and splitter) feeds the DigiAMP+ and both knob boards. The DigiAMP+ powers the Pi through the GPIO header (5.1 V, 2.5 A at most). The Pi's USB-C input is used only before the DigiAMP+ is fitted, never together with it. If the screen draws too much through its touch cable, its 5 V comes from outside: data wires to the Pi, 5 V wire to the external supply only, ground to both. On the table that supply may be a plug-in adapter; in the cabinet it is a 12 V to 5 V converter on the rail. Every story checks `vcgencmd get_throttled`; if low voltage appears and splitting the screen cable does not cure it, an externally powered USB hub that does not feed back into the Pi is added.

### AD-17 — Bluetooth is a receive-only source

- **Binds:** FR44, FR45, NFR3, NFR4
- **Prevents:** a second volume control; strangers connecting; a second sound server beside ALSA.
- **Rule:** The Pi's built-in Bluetooth acts only as a music receiver (A2DP sink) through BlueZ and BlueALSA; no call profiles and no PipeWire or PulseAudio. `bluealsa-aplay` plays into the ALSA loopback (AD-5). She is discoverable and pairable only while a two-minute pairing window is open; trusted devices reconnect at any time. Once the core runs, the phone's volume slider becomes a `set_volume` intent, a phone starting to play becomes a `play` intent for source `bluetooth`, and the source that was playing pauses. On the bench, before the core exists, BlueALSA's own software volume follows the phone's slider.

### AD-18 — One Python hardware layer exposes every part as functions

- **Binds:** Epic 1, all adapters, agent tools
- **Prevents:** test code that is thrown away; several pieces of code driving the same part; the AI touching hardware directly.
- **Rule:** `chandra/hardware/` has one module per component (`system`, `sound`, `bluetooth`, `microphone`, `screen`, `tuner`, `knobs`). Each exposes plain Python functions that do one thing, return simple values, raise `HardwareError` with a readable message, and report events through `on_...` callbacks. The layer knows nothing about modes, state, Claude or the other components' logic, and imports nothing else from `chandra`. It is the only code that talks to the devices. Permanent set-up (systemd units, udev rules, CamillaDSP and Bluetooth config) lives in `deploy/`; the motor firmware on the ESP32 boards stays in `firmware/` and is reached through `knobs`.
- **Demos:** `demo/<component>.py` shows one component using only these functions; `demo/all.py` shows everything together.
- **Later:** the real adapters (AD-12) call these functions. Claude never calls them directly: its tools emit intents (AD-2), the core applies them, and the adapters call the functions.
- **Reference:** every function is listed in `documents/wiki/`. A function that is not in that document is not finished.

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Naming | Python `snake_case`; mode ids `music`, `my_music`, `radio`, `net_radio`, `news`, `pomodoro`, `settings`, `personality`; parameter and value ids lower `snake_case`; knob ids `mode`, `param`, `value`, `volume` |
| Messages | `t` names are `noun.verb` (`state.changed`, `knob.index`, `knob.grab`, `intent.submit`) |
| Times | UTC ISO 8601 in storage; local time only on screen |
| Money | Usage stored in USD micro-units as Anthropic bills it; shown in EUR |
| Errors | Adapters raise typed errors to their supervisor; she speaks an error only when the user asked for something |
| Logging | Structured JSON lines to journald; no audio or transcripts stored beyond the current session |
| Build log | One Markdown file per story, `documents/build-log/<epic>-<story>-<slug>.md`, with `visibility: public` or `private` |
| Config | `/etc/chandramukhi/config.toml`; secrets in `/etc/chandramukhi/secrets.env`; nothing secret in git |
| Language | User-facing text comes from one strings table per language (en, hi, de, ta) |

## Stack

| Name | Version |
| --- | --- |
| Raspberry Pi OS (Debian 13 Trixie, 64-bit) | Trixie, kernel 6.18 |
| Python | 3.13 |
| anthropic (Python SDK) | latest 1.x at Epic 4 start |
| Claude model | claude-opus-5-5 |
| openWakeWord | custom "Chandramukhi" model |
| faster-whisper | multilingual base, int8 |
| piper1-gpl | 1.7.0 |
| CamillaDSP | 4.1.3 |
| librespot | 0.8.0 |
| BlueALSA (`bluez-alsa-utils`) | 4.3.1, Debian 13 package |
| mpv | Debian 13 package |
| rtl-sdr + welle-cli | Debian 13 packages |
| SimpleFOC (Arduino, ESP32) | 2.3.x |
| Chromium (kiosk) | Debian 13 package |
| SQLite | 3 (Python stdlib) |

## Structural Seed

```mermaid
flowchart LR
  MIC[ReSpeaker XVF3800<br/>USB] --> SP[speech pipeline<br/>wake · VAD · STT]
  SP --> AG[agent<br/>Claude API]
  AG <-->|HTTPS| CL[(Claude API<br/>+ web search)]
  AG -->|intents| CORE[chandra-core]
  KA[ESP32 board A<br/>UART0] <-->|serial JSON| CORE
  KB[ESP32 board B<br/>UART2] <-->|serial JSON| CORE
  UI[Chromium kiosk<br/>AMOLED + touch] <-->|WebSocket| CORE
  PH[Phone<br/>Bluetooth A2DP] --> SRC
  CORE --> SRC[sources:<br/>librespot · mpv · SDR · Bluetooth · TTS]
  SRC --> LOOP[ALSA loopback] --> DSP[CamillaDSP] --> AMP[DigiAMP+] --> SPK[coaxial speaker]
  CORE -->|websocket ctl| DSP
  CORE --> DB[(SQLite)]
```

```text
chandramukhi/
  chandra/
    core/        # state, intents, reducer, catalogue
    modes/       # one module per mode
    ports/       # interfaces
    adapters/    # real + fake per port
    hardware/    # functions per component (Epic 1)
    agent/       # Claude tool loop, prompts, spend guard
    app.py
  ui/            # kiosk web app (from the final design)
  firmware/      # ESP32 SimpleFOC knob firmware
  demo/          # one demo per component, plus all.py
  deploy/        # systemd units, udev rules, CamillaDSP config
  tests/
```

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| Voice conversation (FR1–FR7) | `adapters/speech_*`, `agent/` | AD-2, AD-8, AD-9, AD-10 |
| Modes (FR8–FR18) | `modes/` | AD-1, AD-3, AD-11 |
| Knobs (FR19–FR24) | `firmware/`, `adapters/knobs_*` | AD-4, AD-6, AD-7, AD-15 |
| Screen and touch (FR25–FR28) | `ui/`, `adapters/ui_ws` | AD-4, AD-7, AD-14 |
| Bluetooth speaker (FR44–FR45) | `deploy/`, `adapters/source_bluetooth` | AD-5, AD-13, AD-17 |
| Her character (FR36–FR43) | `ui/`, `agent/` | AD-1, AD-14; detail deferred |
| Hardware functions and power | `hardware/`, `demo/`, `deploy/` | AD-15, AD-16, AD-18 |
| Sound (FR29–FR31) | `adapters/audio_camilla`, `deploy/` | AD-5 |
| Cost, offline, reliability (NFR1, NFR3, NFR5) | `agent/`, `app.py`, `deploy/` | AD-10, AD-12, AD-13 |

## Deferred

- **STT model size and Tamil TTS voice:** chosen by benchmark in Epic 4 (whisper base vs tiny vs Moonshine; Tamil voice source).
- **Haiku 5.5 instead of Opus 5.5:** Kamal's choice if measured latency or cost misses NFR1/NFR2.
- **Spotify search path:** Web API vs librespot-only, decided in Epic 4 against Spotify's developer terms at that time.
- **Mic mute control:** hardware switch vs hidden touch action, decided in Epic 2 when the cabinet layout is known.
- **Idle animation detail and night dimming curve:** Epic 3 UI work.
- **Her character (FR36–FR43):** how the layered drawing, moods and wardrobe are rendered and stored, decided at the start of Epic 5 from the prototype.
- **Bluetooth in the menus:** whether it is a mode plugin (AD-3) or only a source, and where the pairing window opens; waits for Kamal's menu decisions. On the bench a command opens the window.
- **Updates and backups:** manual `git pull` and a laptop copy of the library until it hurts.
- **Remote access:** SSH on the home network only; nothing exposed to the internet.
