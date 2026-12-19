# Chandramukhi: Features

*2026-11-30 · Kamal Singh*

What Chandramukhi does, mode by mode. Each feature is defined in its own section as we go. Status: **Decided**, **Proposed**, **Open**.

## The eight modes

| # | Mode | What it covers | Status |
| --- | --- | --- | --- |
| 1 | Music | Spotify | Decided |
| 2 | My Music | Local songs stored on the system card, properly indexed; works offline | Decided |
| 3 | Radio | Local FM and DAB+ stations from the antenna | Decided |
| 4 | Internet Radio | Stations from around the world: she plays what I ask for, or suggests something if I ask | Decided |
| 5 | News | Briefings on demand on any topic: a country ("what is happening in India"), top news in the US, sports ("India vs New Zealand") | Decided |
| 6 | Pomodoro | Focus sessions; she speaks only at the boundaries | Decided |
| 7 | Settings | Sound (bass, treble), screen, timers. Whatever was playing keeps playing | Decided |
| 8 | Personality | How she speaks: humour, chattiness and more. Whatever was playing keeps playing | Decided |

When nothing plays she is idle: not a mode, just a state, with the "alive" animation on the screen.

## Controls: voice first, knobs as her body

Decided 2026-11-30:

- **Voice is the main way to use her.** The knobs are mostly for show: they are her body language. When she acts on a voice request, the knobs turn by themselves and the screen dials follow, so you can see what she did.
- **The knobs still work by hand** for simple changes. Manual use is occasional, so a little depth is acceptable.
- **Four knobs, all motorized,** so every knob always shows the true state.

| Knob | Screen dial | Job |
| --- | --- | --- |
| Front centre | Bottom ribbon: **Mode** | Music · My Music · Radio · Internet Radio · News · Pomodoro · Settings · Personality |
| Front left | Active row: **Parameter** | Which setting of this mode to change |
| Front right | Needle on the active row: **Value** | The value of that setting. When the parameter changes, this knob turns itself to the current value |
| Side | Brief overlay | **Volume**, always |

Model: **Mode → Parameter → Value.** The first parameter is the default, so most of the time only the right knob is turned. After a few seconds without a touch, the parameter knob returns to the default.

### Parameters per mode (final, default first)

| Mode | Parameters and example values |
| --- | --- |
| Music | **Artist** (favourites + recent, "Mariah + Whitney" combos, Any) · Era (1970s … 2000s, Any) · Genre (Pop, R&B, Soul, Ballads, Any) |
| My Music | **Artist** · Album · Era · Genre (Filmi, Ghazal, Qawwali, Any) |
| Radio | **Station** · Band (FM / DAB+) · Favourites (all / favourites only) |
| Internet Radio | **Station** · Country · Genre (Film, Classical, Devotional, Pop, Any) · Favourites |
| News | **Topic** (Top stories, Politics, Business, Cricket, Tech, Science) · Region (World, Switzerland, India, UK, Local) · Length (Headlines, 2, 5, 15 min) · Depth (Brief, Standard, Deep dive) · Time (Last hour, Today, This week) · Source (Any, BBC, SRF, The Hindu) |
| Pomodoro | **Work** (15, 25, 50, 90 min) · Break (5, 10, 15) · Long break (15, 20, 30) · Rounds (2, 3, 4, 6) · Sound (Silence, Rain, Café, Forest, White noise) · Voice (Off, Quiet, Normal) |
| Settings | **Bass** (−3 … +6) · Treble · Brightness · Night dimming · Sleep timer · Alarm · Idle animation (Off, Clock, Waveform, Clock + wave) · Wake word (Chandramukhi, Hey Radio, Off) · Language (English, Hindi, German, Tamil) |
| Personality | **Humour** (Serious, Dry, Balanced, Playful, Humorous) · Chattiness (Quiet, Brief, Balanced, Chatty) · Pace (Slow, Normal, Brisk) · Storytelling (Off, Sometimes, Often) |

Settings and Personality are modes on the mode knob, but turning to them does not stop what is playing: bass and treble are heard changing live. Turning back to the previous mode carries on as before. Wi-Fi and similar setup stay behind the hidden long-press on the screen.

### Personality

Decided 2026-11-30: **one personality**, Chandramukhi herself: soft, caring, natural. She has no alternative characters. Her manner is tuned in its own **Personality** mode, with sliders like bass and treble:

- **Humour:** serious ↔ humorous
- **Chattiness:** quiet ↔ chatty
- **Pace:** slow ↔ brisk (proposed)
- **Storytelling:** brief ↔ detailed (proposed)

### Screen (final, 2026-12-01)

Final design: https://claude.ai/artifact/NHKnD78MGc4r9Lwkjf9CBg (eight modes plus the idle state, drawn at 960 × 540, half the real 1920 × 1080).

Layout, top to bottom, the same in every mode:

1. **Parameter rows (top, about a third of the screen).** Every parameter of the mode is a horizontal tuning scale, one row each, with up to four visible; a thin scroll bar shows when there are more. The scale slides under a fixed red needle, so the chosen value is always in the centre. The active row (the left knob) is lighter, has a red edge and bright text; the right knob turns its scale.
2. **Content area (middle).** Left: what is happening in this mode (song, station, story, countdown, setting) with a music visualiser and a thin progress line where it fits. Right: a **voice panel** with three indicators stacked: listening (soft layered waves), thinking (a row of pulsing dots) and speaking (layered bars). The one in use is bright, the others dimmed.
3. **Mode ribbon (bottom strip).** All eight modes in a row; the current one is filled red. The centre knob moves along it.

Look: true black background; default colours "Mono Red" (white and greys, red needle and highlights); type Space Grotesk for titles, Inter for the rest. Other palettes drawn for comparison: Coolors, Bakelite & Brass, Magic Eye, Nixie.

| Mode | Content area shows |
| --- | --- |
| Music | Now playing (song, artist, album, year), visualiser, progress |
| My Music | Same, marked "From this radio · no internet needed" |
| Radio | Station name, band and lock ("DAB+ · locked"), what is on air |
| Internet Radio | Station name, country it streams from |
| News | Topic as a headline ("India vs New Zealand"), story dots (2 of 4); her speaking waveform carries the news |
| Pomodoro | Large countdown, round and sound ("Round 2 of 4 · Rain"), emptying bar |
| Settings | The setting being changed, large ("Bass +3"), and what is still playing |
| Personality | The setting ("Humour: Playful") and a sample of how she sounds |
| Idle (state) | Parameter rows dimmed, a large faint clock, the screen kept moving against burn-in |

### Hardware impact

- Four MKS 2804 motors instead of two, and two dual FOC boards instead of one: roughly CHF 65–85 more. To confirm with real prices.
- Both knob boards connect to the Pi's GPIO serial pins, not USB (changed 2026-12-19).

## Voice flows

### Music

Decided 2026-11-30: **one suggestion, then wait.** Ask for an artist and she offers one album ("How about *Daydream*, from 1995?"). Yes: she plays it. "Tell me about it": she tells its story. No: she offers one other. "You decide": she picks and plays.

## Cross-cutting decisions

- **Ways to control her:** voice, the knobs, and touch on the screen.
- **Touch is small gestures plus hidden setup.** Tap = pause or play. Tap the dial to jump to a station. Long-press = she starts listening, without the wake word. Settings (Wi-Fi, timers) open with a hidden long-press. No lists, no scrolling, no menus.
- **Local music library** goes on the system microSD card, in its own partition so a reinstall never wipes it. Card: 128 GB A2. Songs are added over Wi-Fi from a laptop and indexed automatically (artist, album, genre, year). Keep a copy on the laptop.
- **USB:** microphone, radio stick and screen touch, straight into the Pi. A powered hub is added only if testing shows the need (changed 2026-12-19).
- **Bluetooth speaker** (added 2026-12-19): a paired phone can play music through her. Its place in the menus is open.
- **Knob board** gets its own power from the 12 V rail, not from the Pi's USB.
- **News needs live web search**, so at least that part of the AI runs in the cloud.

## Open

- [ ] Keep or drop: tape mode (fixed 30-minute side, no skip), "what is this song?", alarm, taste memory, small asks (weather, time).
- [ ] Idle animation: which style, and how it avoids AMOLED burn-in (nothing static, slow drift, dims at night).
- [ ] Ask the screen seller: does the screen need separate power, and how much current does it draw over USB?
- [ ] Define each mode in detail: trigger, behaviour, what she says, screen, knobs, out of scope.
