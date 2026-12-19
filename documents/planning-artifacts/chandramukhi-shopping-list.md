# Chandramukhi: Shopping List

*2026-11-15, updated 2026-12-19 · Kamal Singh*

Everything I need to buy for the build, grouped by the three parts of the build plan. Items marked **measure first** or **decide first** should wait until that is done.

## Buy now

These are decided and do not depend on any measurement.

### Brain

- [x] Raspberry Pi 5, 8 GB
- [x] Active cooler for the Pi 5 (it sits inside a closed wooden cabinet)
- [x] microSD card, 64 GB (have)
- [ ] **Tall 40-pin stacking header and matching longer M2.5 standoffs**, to lift the DigiAMP+ above the active cooler (about 16 mm; measure the cooler first). On 2026-12-19 the cooler had to come off because the DigiAMP+ did not clear it. Needed before any long or heavy test, and before the cabinet is closed
- [ ] Micro-HDMI adapter or cable, for first setup only

### Ears

- [x] ReSpeaker XVF3800 USB 4-Mic Array, the plain version without the XIAO board. Not a HAT version; those clash with the amplifier
- [ ] USB cable for the microphone, short

### Real radio

- [x] RTL-SDR Blog V4L USB stick (covers FM and DAB+)
- [x] Antenna for FM and DAB+ (a telescopic or wire antenna, if the stick does not come with one)
- [ ] Short USB extension cable, to keep the stick away from the Pi's electrical noise

### Power

- [x] 12 V power supply, 6 A (have)
- [x] 12 V splitter with screw terminals (have; check it is rated 5 A or more). The supply's output cable is cut: the supply end goes into the splitter, the cut-off plug runs from one output to the DigiAMP+, four outputs stay free
- [ ] 3D-printed cable clamp for the splitter, so a pull on a cable never reaches the screws
- [ ] Spare USB cable to cut open, in case the screen needs external 5 V. Match it to the screen's touch socket
- [ ] 12 V to 5 V converter. Buy only if the screen needs external 5 V (for the cabinet; on the table a plug-in adapter will do)
- [ ] Powered USB hub. **Buy only if** the Pi reports low voltage even with the screen on external 5 V
- [ ] USB-C supply for the Pi, only for the first three stories (borrow or reuse one)
- [ ] DC panel socket or pigtail that fits the existing cable opening in the back (no new holes)
- [ ] Inline fuse holder and 5 A fuse. **Highly recommended**
- [ ] Hook-up wire, red and black, about 1 mm²
- [ ] Wago connectors or a small terminal block, to share the 12 V rail (not needed if the splitter does it)

### Restoring the cabinet

- [ ] Sandpaper: 120, 180, 240 and 320 grit
- [ ] Fine steel wool, grade 0000
- [ ] Wood cleaner or mineral spirits
- [ ] Wood finish: shellac, Danish oil or furniture wax
- [ ] Brass polish, for the knobs and trim
- [ ] Soft cloths and a small brush
- [ ] Grille cloth, only if the original is torn

### Mounting and small parts

- [ ] M2.5 and M3 standoffs, screws and nuts
- [ ] A plywood or acrylic plate, to mount the electronics on the old chassis points
- [ ] Cable ties and adhesive cable mounts
- [ ] Heat-shrink tubing
- [ ] Dupont jumper wires

## Measure first, then buy

- [x] **5.5" AMOLED touch screen**, 1920 × 1080, HDMI, with USB touch (Surenoo "Case-NO" is the candidate). Ask the seller first: brightness control, Pi 5 support, power need.
- [x] **Screen cable**, micro-HDMI to the screen's HDMI socket
- [x] **6" coaxial speaker:** SB Acoustics SB16PFCR25-4-COAX, a woofer with the tweeter built into its centre (4 Ω + 4 Ω; outer diameter 176 mm, basket 144.5 mm, about 77 mm deep behind its flange, per datasheet). Measure the old speaker's diameter and mounting holes, and the depth available, before ordering.
- [x] **Capacitor**, Mundorf ECAP100-33 (33 µF, 100 V), in series with the tweeter to protect it
- [ ] **Speaker wire**, 1.5 mm², about 4 m

## For high-quality sound

- [x] **Raspberry Pi DigiAMP+** amplifier board (proposed). It sits on the Pi, runs from the 12 V supply and also powers the Pi. One channel drives the coaxial's woofer, the other its tweeter.
- [ ] Speaker gasket or foam sealing tape
- [ ] Felt or wool damping sheet, to line the inside of the cabinet
- [ ] Thin rubber or felt pads, to stop rattles
- [ ] Measurement microphone (miniDSP UMIK-1 class). Needed to blend the coaxial's woofer and tweeter. Borrow one if possible; it is used once.

## The motorized knobs

Buy and film these separately from the main build.

- [x] 3 × MKS 2804 gimbal motor with built-in AS5600 sensor
- [x] 2 × Makerbase MKS ESP32 dual SimpleFOC board
- [ ] 1 × USB-C data cable, to load the firmware from the laptop
- [ ] 2 × cable for the boards' 4-pin J1 serial connector (check the connector type on the board)
- [ ] 6 mm rod for the shaft extensions (**measure the knob bore first**)
- [ ] 3D-printing filament, or a printing service, for the motor adapters and bushings

## Tools, if I don't have them

- [ ] Soldering iron and solder
- [ ] Multimeter
- [ ] Wire stripper and side cutters
- [ ] Small screwdriver set
- [ ] Calipers, for the dial window, speaker and knob shafts

## Before ordering

1. Measure the old speaker, the depth behind it and the knob shafts.
2. Confirm the amplifier board (Raspberry Pi DigiAMP+ is proposed).
3. Check what the radio already has: the back cable opening, the grille cloth and the chassis mounting points.
