---
title: Chandramukhi PRD
status: final
created: 2026-12-01
updated: 2026-12-19
---

# Chandramukhi PRD

*Kamal Singh · 2026-12-01 · personal build, filmed for YouTube*

## 1. Summary

Chandramukhi is a 1930s Swiss valve radio, bought for CHF 1, rebuilt as an AI radio. She plays any music you ask for, real and internet radio, and news briefings on any topic, without ever pulling you into a feed. You talk to her; she lives on the screen as an illustrated character whose face shows what she feels and whose look changes every day; her knobs turn by themselves when she acts.

**Why.** Today the device that plays music is the same device that distracts you. Chandramukhi separates the two again: all the music, none of the pull. The full story (the 2003 tape recorder) is in `chandramukhi-introduction.md`.

**Who.** One user, Kamal, at his desk at home. The build is also the content of a YouTube series, so the process, the reveal and her look on camera matter.

## 2. Goals and non-goals

**Goals**

- G1. Ask for music, radio or news by voice and get it, with one suggestion at a time.
- G2. Keep focus: Pomodoro sessions, no lists, nothing to scroll, quiet unless needed.
- G3. Look and feel like an antique radio that is alive: restored cabinet, original knobs, a living character on the screen, knobs that move.
- G4. Run on the monthly Claude API allowance (€100) with room to spare.
- G5. Be filmable and readable: each epic ends in something worth showing, and each story becomes one build log entry.

**Non-goals**

- Video, feeds, notifications, album art grids, browsing lists.
- Bluetooth beyond playing music from a phone: no calls, and no sending her sound to Bluetooth headphones or other speakers.
- A product for other people. One unit, one owner.
- Multi-room audio, calls, smart-home control.

## 3. Design principles

1. **Minimalist.** Nothing extra; any part that does not earn its place goes.
2. **Quiet by default.** She speaks only when needed.
3. **One suggestion, never a list.**
4. **Voice first, knobs as her body.** The knobs show what she did and still work by hand.
5. **My hand always wins.** A turning knob yields to a hand, silently.
6. **An AI radio, but a radio.** Real stations stay in.
7. **Antique outside.** Restored cabinet, original knob caps, unlabelled knobs.

## 4. Features and functional requirements

FR IDs are stable; later documents refer to them.

### F1. Voice conversation

- **FR1.** She wakes on the wake word "Chandramukhi" and answers with a short old-radio crackle.
- **FR2.** She also starts listening on a 1-second long-press on the screen.
- **FR3.** She understands requests in English, Hindi, German and Tamil, and answers in the language set in Settings.
- **FR4.** She carries out any control that a knob or touch can do ("radio", "a little softer", "more bass", "80s Hindi").
- **FR5.** The screen's voice panel shows when she is listening, thinking and speaking.
- **FR6.** She has one personality: warm, witty and playful, a 92-year-old radio who knows it ("I live in this radio. The rent is very low."), with Indian warmth (Kishore da, Lata ji, Rafi sahab). How flirty she is, is still open (section 8). Humour, anger, chattiness, pace and storytelling follow the Personality settings, all the way to the extremes: at Anger 100% she screams and curses; at Humour 80% she tells a joke and laughs. Asking her to tone it down brings her straight back to normal.
- **FR7.** While she listens or speaks, music ducks and returns afterwards.

### F2. Modes (eight)

*The menus are being fine-tuned in the prototype (FR25). Where the prototype and this list differ is listed in section 8; this list is updated once the menus are settled.*

- **FR8. Music (Spotify).** Ask for an artist and she offers one album ("How about *Daydream*, from 1995?"). Yes plays it; "tell me about it" gets its story; no gets one other suggestion; "you decide" lets her pick. Parameters: Artist, Era, Genre.
- **FR9. Artist dial.** Holds about 15 favourite and recent artists, never the whole catalogue. A voice request for two artists adds a combined entry ("Mariah + Whitney") that mixes both. "Any" lets the other parameters decide.
- **FR10. My Music.** Plays songs stored on the radio, without internet. Parameters: Artist, Album, Era, Genre.
- **FR11. Local library.** Songs live in their own partition on the system card, are added over Wi-Fi from a laptop and are indexed automatically by artist, album, era and genre.
- **FR12. Radio.** Plays local FM and DAB+ stations from the antenna. Parameters: Station, Band, Favourites.
- **FR13. Internet Radio.** Plays stations from around the world; plays what is asked for, or suggests one when asked. Parameters: Station, Country, Genre, Favourites.
- **FR14. News.** Gives a spoken briefing on any topic, country or sport, from live sources ("what is happening in India", "India vs New Zealand"). Parameters: Topic, Region, Length, Depth, Time, Source. "Next story" moves on.
- **FR15. Pomodoro.** Runs focus sessions with breaks and rounds; she speaks only at the boundaries. Parameters: Work, Break, Long break, Rounds, Sound, Voice.
- **FR16. Settings.** Bass, Treble, Brightness, Night dimming, Sleep timer, Alarm, Idle animation, Wake word, Language. Whatever is playing keeps playing.
- **FR17. Personality.** Humour, Anger, Chattiness, Pace, Storytelling, each from 0% to 100% in steps of 10, set by knob or by voice ("anger to 100%", "tone it down"). Her face takes the centre of the screen while a value changes, and she reacts at once in voice and face. Whatever is playing keeps playing.
- **FR18.** Each mode remembers its parameter values between uses.

### F3. Knobs

- **FR19.** Four knobs: centre = mode, left = which parameter, right = its value, side = volume. *(The prototype uses a different layout, mode plus one tape for each of the mode's three settings; to be decided with the menus, section 8. Kamal has three motors as of 2026-12-19, so Phase 1 proves three.)*
- **FR20.** All four have motors. When she acts by voice, the affected knobs turn to the new position, in the order mode → parameter → value.
- **FR21.** Knobs click at each value (detents) and stop at the ends of a range.
- **FR22.** A hand always overpowers a turning knob; she stops and yields without a sound.
- **FR23.** In Pomodoro, the value knob turns back slowly as time runs down.
- **FR24.** After a few seconds without a touch, the parameter knob returns to the mode's first parameter.

### F4. Screen and touch

- **FR25.** The screen follows the prototype (`https://claude.ai/artifact/NHKnD78MGc4r9Lwkjf9CBg`). At home she fills the screen and greets you ("Namaste, Kamal! What would you like to hear?"). When something plays or a menu is open she moves to the top left, the mode's picture and the title sit on the right (record, globe, radio dial), and four coloured tapes run across the bottom: MODE and the mode's three settings, each turning like a dial.
- **FR26.** The screen moves in step with the knobs.
- **FR27.** Touch: drag a tape sideways to turn it; tap pauses or plays; tap a row's value to jump to it; long-press listens; a hidden 5-second corner press opens setup (Wi-Fi). No swiping, no lists.
- **FR28.** After a while with nothing changed, the tapes slide away and she fills the screen again, resting: she blinks, her eyes drift and come back to you, and she moves gently so the AMOLED does not burn in. It dims at night. When she goes to sleep her eyes close and the screen goes dark.
- **FR35.** See F7 for her character on the screen.

### F7. Her character on the screen

- **FR36. An illustrated Chandramukhi.** A painted young woman lives on the screen, drawn in layers (face, hair, clothes, jewellery) so that each part can move and change.
- **FR37. What she is doing.** Five states set her eyes and head: idle (eyes drift, blinks), listening (looks at you, brows up, ear turned), thinking (looks up), speaking (looks at you, mouth moves), music (sways with the song).
- **FR38. How she feels.** On top of that she shows one mood at a time, from a fixed set: admiration, adoration, beauty, amusement, awe, calm, craving, empathy, entranced, excitement, interest, joy, nostalgia, relief, romance, satisfied, flirty, surprise, shy, sleepy. Each mood is a mix of about 20 face controls (each brow end, crooked smile, lids, mouth, pucker, blush, iris size, gaze) plus small ink extras (hearts, stars, laugh lines, "zz", a hop). Claude chooses the mood with every reply, from this set only.
- **FR39. Difficult moods.** The set gains a few uncomfortable moods so the personality extremes can be shown: at least annoyed, angry and furious (for the Anger 100% demo), and probably sad and bored. *(Not yet in the prototype.)*
- **FR40. With the music.** For each kind of song (rock, metal, bhangra, hip-hop, reggae, latin, trance, dance, playful, groove, jazz, ballad, romance, tender, calm) she has her own faces for verse and chorus, nods and sways to the tempo, and sings along on ballads. Nothing she does repeats exactly, but it stays within each style's range.
- **FR41. A new look every day.** On day one she wears her usual look (open wavy hair, denim jacket, triangle earrings, clip). Every day after that she picks a new outfit from the date: Indian or western in pairs of days; nine hairstyles; saree, anarkali, kurta, chikankari, block print, shawl, Nehru jacket, denim, blazer, turtleneck, hoodie, leather, dress, each in its own colours; earrings, necklaces, glasses and hair flowers that suit the outfit and the hairstyle.
- **FR42. Festivals and seasons.** On festivals she dresses for the day (Diwali: red saree, bun, tikka; Holi: chikankari and marigolds), from a calendar worked out each year, plus family days such as birthdays. The season guides her clothes (shawls and turtlenecks in winter, summer dresses and sunglasses in summer).
- **FR43. Dress on request.** "Wear a saree", "put on your glasses", "change your hair", "something Indian", "your usual look". The new look arrives behind three coloured circles, and she comments on it ("Now I look like I read books."). She refuses what is not in her wardrobe.

### F5. Sound

- **FR29.** One coaxial speaker, driven by the amplifier: woofer and tweeter on separate channels.
- **FR30.** Volume, bass and treble are set in software and change without gaps in the sound.
- **FR31.** At low volume the bass is raised slightly so quiet music does not sound thin.

### F8. Bluetooth speaker

- **FR44. Play from a phone.** A paired phone, tablet or laptop can use Chandramukhi as a Bluetooth speaker: she appears as "Chandramukhi" in its Bluetooth list, and whatever it plays comes out of her speaker with her own volume, bass and treble. It works without internet. The most recently started source plays; the other one pauses.
- **FR45. Pairing.** A new device can pair only during a two-minute pairing window that Kamal opens. Known devices reconnect by themselves. Outside the window, unknown devices can neither find her nor connect.

*How Bluetooth shows up in the menus is settled with the rest of the menus (section 8).*

### F6. Cabinet

- **FR32.** The cabinet is cleaned, sanded and polished; the original knob caps stay.
- **FR33.** The screen sits flush in the front panel below the grille, as in the target photo.
- **FR34.** Everything fits inside the cabinet; one power cable leaves through the back.

## 5. Non-functional requirements

- **NFR1. Cost.** Claude API spend stays under €60 a month in normal use, leaving headroom in the €100 allowance. Spend is logged per day.
- **NFR2. Response time.** From the end of speech to the first word of her reply: under 3 seconds for simple commands, under 8 seconds for a news briefing. Knob and touch changes take effect within 100 ms.
- **NFR3. Offline.** Without internet, My Music, Radio, Bluetooth and Pomodoro still work with knobs and touch. She says once that she cannot hear requests right now.
- **NFR4. Privacy.** Only audio after the wake word or long-press leaves the house. A physical way to mute the microphone exists. Only devices paired by Kamal can play over Bluetooth.
- **NFR5. Reliability.** She starts by herself after a power cut and is ready within 60 seconds. A crash in one part (for example Spotify) does not stop the others.
- **NFR6. Noise and heat.** No audible fan noise at normal volume; the closed cabinet stays within the Pi's safe temperature.
- **NFR7. Safety.** Only 12 V enters the cabinet; no mains voltage inside. A 5 A fuse between supply and splitter is **highly recommended**. Kamal builds without one for now (2026-12-19) and relies on the supply's own protection, so she is unplugged from the wall when nobody is there until a fuse is fitted.
- **NFR8. Burn-in.** No screen element stays still for more than a few minutes. Her daily change of look helps; a mostly white background does not (section 8).

## 6. Scope and build order

Four phases, set by Kamal on 2026-12-19. Each phase is detailed when it begins; only Phase 1 is planned in full now.

| Phase | Epics | Result |
| --- | --- | --- |
| **1. On the table** | Epic 1 | Every component connected, powered and working as expected, outside the radio |
| **2. Into the radio** | Epic 2 | Cabinet restored, screen slot cut, 3D-printed parts made, every component mounted inside |
| **3. The agent** | Epic 3 (radio software: modes, screen, knobs), Epic 4 (voice agent) | She plays, listens, thinks and answers |
| **4. Her personality** | Epic 5 | Her character, moods, wardrobe and way of speaking |

### Phase 1: on the table

One story per component, in this order. Each is added to the parts already running, so the table set-up grows until everything runs at once.

| Story | Component | It works when |
| --- | --- | --- |
| 1.1 | Raspberry Pi 5, cooler, card | It boots, stays cool and is reachable from the laptop |
| 1.2 | AMOLED touch screen | It shows a full-screen page and reacts to touch |
| 1.3 | 12 V supply and splitter | Every output measures right; a fuse is highly recommended |
| 1.4 | DigiAMP+ amplifier and coaxial speaker | The amplifier powers the Pi, and music plays cleanly with volume, bass and treble |
| 1.5 | Bluetooth (built into the Pi) | A phone plays music through her (FR44, FR45) |
| 1.6 | ReSpeaker microphone | A voice 3 m away is recorded clearly while music plays |
| 1.7 | RTL-SDR stick and antenna | Local FM and DAB+ stations play through the speaker |
| 1.8 | First motorized knob | It clicks, stops at its ends, turns by itself and yields to a hand |
| 1.9 | All three motorized knobs | All three do the same, independently |
| 1.10 | Everything together | All parts run at once for two hours, with no low-voltage warning |

**Not in Phase 1:** the cabinet, 3D-printed parts, Spotify, the modes, the final screen design, the wake word, Claude and her voice. 

**Software in Phase 1.** A Python hardware layer gives every component a set of simple functions: play a song, set the volume, scan for stations, turn a knob. Each component has a small demo script that uses only these functions, and one final demo shows everything together. The functions are the base for everything later: in Phase 3 the AI controls the radio through them. Each function, what it does and how to call it, is documented in `documents/wiki/`.

### Build log

- Every Phase 1 story ends with a build log entry, written as a blog post: what was added, how it was connected, what went wrong, what was measured, and photos. A story is not done until its entry is written.
- Entries live in `documents/build-log/`, one file per story. Where they are published is still open (section 8).
- The moving knobs are no longer a secret (Kamal, 2026-12-19), so every entry may show them.
- The same habit continues in later phases.

## 7. Success measures

- She is used daily for a month without being taken apart.
- At least 80 % of voice requests are handled right the first time (logged).
- Monthly Claude spend under €60.
- **Counter-measure:** if she is used to browse (repeated "something else" more than five times in a row), the one-suggestion design is failing.

## 8. Risks and open questions

- **Spotify access.** Playback needs Spotify Premium and their developer terms; access rules may limit what she can do. Fallback: My Music and Internet Radio.
- **Hindi and Tamil voices.** Local speech engines may lack good voices for these. To test in Epic 4.
- **Space behind the panel** is still unmeasured; four motors, the screen and the speaker must fit.
- **Cabinet date and model:** the docs say 1934 and Mediator M27A; Kamal calls it 1932. Check the type plate in Epic 2.
- **Screen seller questions:** brightness control, Pi 5 support, USB power draw.

- **Power.** The DigiAMP+ gives the Pi 2.5 A, and Raspberry Pi recommends an externally powered USB hub when it is used with a Pi 4 or later. Kamal starts without a hub (2026-12-19): the knob boards use GPIO and the 12 V supply, and the screen gets its own 5 V if needed, which leaves the microphone, radio stick and touch on USB. Every story checks for low-voltage warnings; a hub is added only if they appear.
- **Screen power.** The screen seems to take its power through the touch USB cable. If that is too much for the Pi, the cable is split: data to the Pi, 5 V from an external supply. Last resort: no touch, which would lose long-press to listen, tap to pause and the hidden Wi-Fi setup (FR2, FR27).
- **Speaker size.** The speaker is bought in Phase 1 but must fit the cabinet in Phase 2: measure the old speaker's opening and the depth behind it before ordering.
- **Bluetooth and focus.** A phone playing through her brings the phone back into the room, which she was meant to replace. Accepted by Kamal on 2026-12-19; Bluetooth is an extra source, not the main way to use her.
- **Where the build log is published** (own site, YouTube posts, other) is not decided.

**Open from the prototype (2026-12-18), to settle while Kamal fine-tunes the menus:**

- **Modes.** The prototype has Music (Spotify and "This radio" playlists, so My Music is folded in), News, Podcasts (new), Internet Radio, Local Radio and Settings. Pomodoro is missing; Personality sits under Settings › Her.
- **Settings values.** All settings share one −3…+6 scale; Brightness, Night dimming, Alarm and Sleep timer need their own. Wake word, Language and Idle animation are missing; Balance is new.
- **Personality dials.** Settings › Her has Humour, Chattiness and Pace on −3…+6; FR17 wants Anger and Storytelling too, on 0–100 %. In the prototype the dials do not yet change her lines or face.
- **Volume.** Kamal has three motors, not four. With four knobs used for mode and three tapes, volume needs a place. Proposal: a fifth, motorless endless encoder, plus voice, plus Settings › Sound for start-up and night limits.
- **White background.** The prototype screen is nearly white (#FDFDFC). On an AMOLED that means the most power, heat and wear; a warm dark background was the earlier choice.
- **Bluetooth in the menus.** Its own mode, an entry in another mode, or no menu at all (it simply plays when a phone starts); also where the pairing window is opened.
- **Local Radio bands.** Long, Medium and Short Wave appear in the prototype; the RTL-SDR stick covers FM and DAB+ only.
- **How flirty she is.** "Flirty" is her most-used mood; the first brief said soft, caring, natural.
- **Languages.** She understands haan, nahi, shukriya but answers only in English so far.
- **Music in the films.** Real songs played on camera will trigger YouTube copyright claims; filmed scenes need music cleared for YouTube.
- **Mic mute:** the earlier "mode knob off = mic off" idea no longer fits a motorized mode knob; a separate mute switch or a hidden touch action is needed.
