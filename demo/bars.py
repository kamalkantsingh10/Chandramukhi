"""Shows the loudness of the music as moving bars, and bass and treble as two dials.

python3 -m demo.bars      newest sound on the right; stop with Ctrl+C

It only reads from CamillaDSP. The level is taken before the volume control, so quiet
music moves the bars too. The dials are drawn above her name and the bars below it.
Between the dials a Bluetooth sign shows if a phone is connected, without its name.
"""

import functools
import gzip
import json
import math
import signal
import sys
import threading
import time

import websocket  # only on the Pi

from chandra.hardware import HardwareError, bluetooth

WIDTH, LINE = 1920, 1920 * 2
TOP, STEPS, STEP_H, GAP = 840, 20, 11, 3  # 20 steps of 11 pixels: 840 to 1060
BARS, BAR_W, BAR_GAP = 48, 40, 8
QUIET_DB, LOUD_DB = -50, -8
FRAMES = 15  # a second

DIAL_TOP, DIAL, LETTER_H = 20, 340, 80  # the dials end at 440, above her name
COLUMNS = (310, 790, 1270)  # left edges of bass, Bluetooth, treble
LOWEST, HIGHEST, DEGREES = -3, 6, 22.5  # 0 points straight up
AMBER, DIM, WHITE = (255, 150, 0), (70, 50, 20), (255, 255, 255)
PHONE = {  # the word under the Bluetooth sign and the sign's colour
    "off": ("Off", (45, 45, 55)),
    "none": ("No phone", (45, 45, 55)),
    "pairing": ("Pairing...", (0, 110, 255)),
    "connected": ("Connected", (0, 90, 210)),
    "playing": ("Playing", (70, 170, 255)),
}
LETTERS = "/usr/local/lib/chandramukhi/letters.gz"  # installed with the startup picture


def colour(red, green, blue):
    return (red >> 3 << 11 | green >> 2 << 5 | blue >> 3).to_bytes(2, "little")


BLACK = colour(0, 0, 0)
OFF = BLACK * BAR_W
BLANK = BLACK * WIDTH


def cell(step):
    """One step of a bar: amber below, red at the top."""
    share = step / (STEPS - 1)
    return colour(255, int(176 - 130 * share), 0) * (BAR_W - BAR_GAP) + BLACK * BAR_GAP


CELLS = [cell(step) for step in range(STEPS)]


def height(db):
    """How many steps are lit for this level."""
    share = (db - QUIET_DB) / (LOUD_DB - QUIET_DB)
    return round(STEPS * min(1, max(0, share)))


def picture(heights):
    rows = []
    for step in reversed(range(STEPS)):
        row = b"".join(CELLS[step] if tall > step else OFF for tall in heights)
        rows.append(row * (STEP_H - GAP) + BLANK * GAP)
    return b"".join(rows)


def load_letters(path=LETTERS):
    with gzip.open(path) as file:
        data = file.read()
    letters, at = {}, 0
    while at < len(data):
        code, width = data[at], data[at + 1]
        letters[chr(code)] = (width, data[at + 2:at + 2 + width * LETTER_H])
        at += 2 + width * LETTER_H
    return letters


def add_line(dial, start, end, thick, tone):
    """A line with round, soft ends. start and end are (x, y) from the middle of the dial."""
    (x1, y1), (x2, y2) = start, end
    dx, dy, middle = x2 - x1, y2 - y1, DIAL / 2
    length = dx * dx + dy * dy
    for y in range(int(min(y1, y2) - thick - 1), int(max(y1, y2) + thick + 2)):
        for x in range(int(min(x1, x2) - thick - 1), int(max(x1, x2) + thick + 2)):
            along = min(1, max(0, ((x - x1) * dx + (y - y1) * dy) / length))
            cover = min(1, thick - math.hypot(x - x1 - along * dx, y - y1 - along * dy))
            if cover > 0:
                at = 2 * (int(y + middle) * DIAL + int(x + middle))
                dial[at:at + 2] = colour(*(int(part * cover) for part in tone))


@functools.cache
def dial_rows(value):
    """The dial without its name, as rows of pixels."""

    def spot(level, distance):
        angle = math.radians(level * DEGREES)
        return distance * math.sin(angle), -distance * math.cos(angle)

    dial = bytearray(DIAL * DIAL * 2)
    for half in range(2 * LOWEST, 2 * HIGHEST + 1):
        level = half / 2
        lit = min(0, value) <= level <= max(0, value)
        add_line(dial, spot(level, 128 if half % 2 else 118), spot(level, 150), 4, AMBER if lit else DIM)
    add_line(dial, spot(value, 20), spot(value, 98), 7, WHITE)
    return [bytes(dial[row * DIAL * 2:(row + 1) * DIAL * 2]) for row in range(DIAL)]


@functools.cache
def label_rows(text):
    letters = load_letters()
    shown = [letters[char] for char in text]
    left = (DIAL - sum(width for width, _ in shown)) // 2
    rows = []
    for row in range(LETTER_H):
        line = b"".join(colour(v, v, v) for width, cells in shown for v in cells[row * width:(row + 1) * width])
        rows.append((BLACK * left + line).ljust(DIAL * 2, b"\0"))
    return rows


@functools.cache
def sign_rows(tone):
    """The Bluetooth sign."""
    sign = bytearray(DIAL * DIAL * 2)
    top, bottom, high, low = (0, -115), (0, 115), 58, -58
    for start, end in ((top, bottom), (top, (high, low)), ((high, low), (low, high)), (bottom, (high, high)), ((high, high), (low, low))):
        add_line(sign, start, end, 9, tone)
    return [bytes(sign[row * DIAL * 2:(row + 1) * DIAL * 2]) for row in range(DIAL)]


@functools.lru_cache(maxsize=8)
def top_part(values, targets, phone, blink):
    """The dials, the Bluetooth sign and their names: the whole width, DIAL + LETTER_H rows high."""
    bass, treble = (
        dial_rows(value) + label_rows(f"{name} {target:+g}" if target else f"{name} 0")
        for name, value, target in zip(("Bass", "Treble"), values, targets)
    )
    word, tone = PHONE[phone]
    if phone == "pairing" and blink:
        tone = PHONE["none"][1]
    middle = sign_rows(tone) + label_rows(word)
    first, between = BLACK * COLUMNS[0], BLACK * (COLUMNS[1] - COLUMNS[0] - DIAL)
    last = BLACK * (WIDTH - COLUMNS[2] - DIAL)
    return b"".join(first + a + between + b + between + c + last for a, b, c in zip(bass, middle, treble))


def phone_state():
    try:
        now = bluetooth.status()
        if now["connected"]:
            return "playing" if now["playing"] else "connected"
        return "pairing" if bluetooth._pairing.is_running() else "none"
    except HardwareError:  # Bluetooth is off or restarting
        return "off"


def nearer(value, target):
    """One step of a quarter towards the target, so the needle turns smoothly."""
    step = max(-0.25, min(0.25, target - value))
    return round((value + step) * 4) / 4


def main():
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    heights = [0] * BARS
    for quarter in range(4 * LOWEST, 4 * HIGHEST + 1):
        dial_rows(quarter / 4)  # drawn once now, so the needles move without waiting
    needles, targets, frame = (0.0, 0.0), (0.0, 0.0), 0
    phone = ["none"]

    def watch_phone():
        while True:
            phone[0] = phone_state()
            time.sleep(1)

    threading.Thread(target=watch_phone, daemon=True).start()
    meter = websocket.create_connection("ws://127.0.0.1:1234", timeout=3)
    with open("/dev/fb0", "r+b", buffering=0) as screen:

        def ask(question):
            meter.send(json.dumps(question))
            return json.loads(meter.recv())[question]["value"]

        def draw():
            screen.seek(TOP * LINE)
            screen.write(picture(heights))
            screen.seek(DIAL_TOP * LINE)
            screen.write(top_part(needles, targets, phone[0], frame // 8 % 2 == 1))

        try:
            following = time.monotonic()
            while True:
                heights = heights[1:] + [height(max(ask("GetCaptureSignalRms"), default=QUIET_DB))]
                if frame % 3 == 0:
                    filters = json.loads(ask("GetConfigJson"))["filters"]
                    targets = tuple(float(filters[name]["parameters"]["gain"]) for name in ("bass", "treble"))
                needles = tuple(nearer(*pair) for pair in zip(needles, targets))
                frame += 1
                draw()
                following = max(following + 1 / FRAMES, time.monotonic())
                time.sleep(max(0, following - time.monotonic()))
        except KeyboardInterrupt:
            pass
        finally:
            for top, rows in ((TOP, STEPS * STEP_H), (DIAL_TOP, DIAL + LETTER_H)):
                screen.seek(top * LINE)
                screen.write(BLANK * rows)
            meter.close()


if __name__ == "__main__":
    main()
