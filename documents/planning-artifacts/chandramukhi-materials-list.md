# Chandramukhi: List of Materials

*2026-11-15, updated 2026-12-19 · Kamal Singh*

Every material that goes into the build, with quantity and purpose. Tools are not included; they are in the shopping list.

Status: **Have** = already owned, **Decided** = ready to buy, **Measure** = needs a measurement first, **Open** = choice not yet made.

## The radio

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 1 | 1934 Swiss radio cabinet (M27A) | 1 | The body | Have |
| 2 | Original knob caps | 3 | Stay on the front | Have |

## Electronics

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 3 | Raspberry Pi 5, 8 GB | 1 | The brain | Have, 8 GB to confirm |
| 4 | Active cooler for Pi 5 | 1 | Cooling inside the closed cabinet | Have |
| 5 | microSD card, 64 GB | 1 | System, software and local songs; a larger one can replace it later | Have |
| 6 | 5.5" AMOLED touch screen, 1920 × 1080, HDMI | 1 | The front screen | Have, power need to test |
| 7 | Screen cable (micro-HDMI to HDMI) | 1 | Screen to Pi | Have |
| 8 | ReSpeaker XVF3800 USB 4-Mic Array (plain version, without XIAO board) | 1 | Her ears, behind the front cloth; removes the music from what she hears | Have |
| 9 | Raspberry Pi DigiAMP+ amplifier board | 1 | One channel drives the coaxial's woofer, the other its tweeter; volume, bass, treble in software. Also powers the Pi | Have |
| 10 | 6" coaxial speaker, SB Acoustics SB16PFCR25-4-COAX, 176 mm outside, about 77 mm deep behind its flange; the cabinet's speaker hole is roughly 140 mm (Kamal, 2026-12-19), so it mounts behind the panel on a spacer ring; flat space and depth still to measure (4 Ω + 4 Ω): a woofer with the tweeter built into its centre | 1 | Her voice; woofer on one amplifier channel, tweeter on the other | Have, check that it fits the cabinet opening and depth |
| 11 | Capacitor, Mundorf ECAP100-33, 33 µF, 5 %, 100 V | 1 | In series with the tweeter. Back-up protection only: with 4 Ω it filters from about 1.2 kHz, and the tweeter is rated for use from 3.5 kHz, so the software crossover must always be active | Have |
| 12 | RTL-SDR Blog V4L USB stick | 1 | FM and DAB+ stations | Have |
| 13 | FM and DAB+ antenna | 1 | Reception | Have |

## Power

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 14 | 12 V power supply, 6 A | 1 | Powers everything | Have |
| 15 | Powered USB hub | 1 | Only if the Pi reports low voltage even with the screen on external 5 V | Buy only if needed |
| 15a | 12 V to 5 V converter | 1 | External 5 V for the screen | Buy only if needed |
| 16 | DC socket or pigtail | 1 | Power entry through the existing back opening | Decided |
| 17 | Inline fuse holder with 5 A fuse | 1 | Protection on the 12 V rail | **Highly recommended**, not fitted yet |
| 18 | 12 V splitter with screw terminals | 1 | Shares the 12 V rail: one output to the DigiAMP+, two to the knob boards, two free | Have, check it is rated 5 A or more |
| 18a | 3D-printed cable clamp | 1 | Holds the cables at the splitter | To design |

## Wiring

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 19 | Hook-up wire, red and black, 1 mm² | 2 m each | Power wiring | Decided |
| 20 | Speaker wire, 1.5 mm² | 4 m | Amplifier to speaker | Decided |
| 21 | Short USB cables | 2 | Microphone, and SDR extension | Decided |
| 21a | Spare USB cable, to cut | 1 | Split cable for the screen: data to the Pi, 5 V from outside | Only if needed |
| 21b | USB-C data cable | 1 | Loads the knob firmware from the laptop | Decided |
| 22 | Dupont jumper wires | 1 set | Small signal connections | Decided |
| 23 | Heat-shrink tubing | 1 set | Insulating joints | Decided |
| 24 | Cable ties and adhesive mounts | 1 set | Tidy routing | Decided |

## Mounting

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 25 | Plywood or acrylic plate | 1 | Holds the electronics on the old chassis points | Measure the chassis |
| 26 | M2.5 and M3 standoffs, screws, nuts | 1 set | Fixing boards to the plate | Decided |

## Sound quality

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 27 | Speaker gasket or foam sealing tape | 1 | Seals the speaker to the front board, stops air leaks | Proposed |
| 28 | Felt or wool damping sheet | 1 sheet | Lines the inside walls, softens the boxy sound | Proposed |
| 29 | Thin rubber or felt pads | 1 set | Under the plate and loose parts, stops rattles | Proposed |
| 30 | Measurement microphone, miniDSP UMIK-1 class | 1 | Needed to blend woofer and tweeter, and to correct the cabinet's tone | Needed, borrow if possible |

## Cabinet restoration

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 31 | Sandpaper, 120 / 180 / 240 / 320 grit | A few sheets each | Sanding the wood | Decided |
| 32 | Steel wool, grade 0000 | 1 pack | Final smoothing | Decided |
| 33 | Wood cleaner or mineral spirits | 1 bottle | Removing old dirt and wax | Decided |
| 34 | Wood finish: shellac, Danish oil or wax | 1 | The new polish | Open |
| 35 | Brass polish | 1 | Knobs and trim | Decided |
| 36 | Soft cloths | A few | Applying finish and polish | Decided |
| 37 | Grille cloth | 1 piece | Only if the original is torn | Check the original |

## The motorized knobs

| # | Material | Qty | Used for | Status |
| --- | --- | --- | --- | --- |
| 38 | MKS 2804 gimbal motor with AS5600 sensor | 3 | Motorized knobs; a fourth for volume is open | Have 3 |
| 39 | Makerbase MKS ESP32 dual SimpleFOC board | 2 | Each drives up to two motors; three motors need both | Have, quantity to confirm |
| 40 | 4-pin serial cable for connector J1 | 2 | Knob boards to the Pi's GPIO pins | Check the connector |
| 41 | 6 mm rod | 1 short length | Shaft extensions | Measure the knob bore |
| 42 | 3D-printing filament | 1 small spool | Motor adapters and bushings | Decided |
