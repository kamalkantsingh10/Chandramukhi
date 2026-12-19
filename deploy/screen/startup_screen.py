"""Show her name, and under it a line that says what is happening, until the service stops.

The line shows, in this order:
  1. a message, if there is one:  echo "Installing..." > /run/chandramukhi/message
     (an empty message removes it)
  2. for 10 seconds, a USB part that was just plugged in or removed
  3. "Starting..." while the Pi starts, then "Ready" and the time

The picture moves a few pixels every minute so it does not burn into the AMOLED.
"""
import fcntl
import gzip
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

WIDTH, HEIGHT, LINE = 1920, 1080, 1920 * 2
HERE = Path(__file__).parent
FB = Path("/sys/class/graphics/fb0")
MESSAGE = Path("/run/chandramukhi/message")
TTY = 8  # a spare text console; the normal login stays on 1
KDSETMODE, KD_TEXT, KD_GRAPHICS = 0x4B3A, 0, 1
PLACES = [(0, 0), (12, 6), (24, 0), (12, -12), (0, -24), (-12, -12), (-24, 0), (-12, 12)]
TEXT_TOP, LETTER_H, TEXT_MAX = 720, 80, 1700
GREY = [(v >> 3 << 11 | v >> 2 << 5 | v >> 3).to_bytes(2, "little") for v in range(256)]


def moved(picture, dx, dy):
    """The picture moved by dx, dy pixels. Its edges are black, so wrapping is invisible."""
    cut = (-dx * 2 - dy * LINE) % len(picture)
    return picture[cut:] + picture[:cut]


def load_letters():
    data = gzip.decompress((HERE / "letters.gz").read_bytes())
    letters, at = {}, 0
    while at < len(data):
        code, width = data[at], data[at + 1]
        size = width * LETTER_H
        letters[chr(code)] = (width, data[at + 2:at + 2 + size])
        at += 2 + size
    return letters


def with_text(picture, text, letters):
    """The picture with one centred line of text under the name."""
    shown, width = [], 0
    for char in text:
        letter = letters.get(char, letters["?"])
        if width + letter[0] > TEXT_MAX:
            break
        shown.append(letter)
        width += letter[0]
    result = bytearray(picture)
    left = (WIDTH - width) // 2
    for row in range(LETTER_H):
        pixels = b"".join(GREY[v] for w, cell in shown for v in cell[row * w:(row + 1) * w])
        start = (TEXT_TOP + row) * LINE + left * 2
        result[start:start + len(pixels)] = pixels
    return bytes(result)


def usb_parts():
    """Names of the plugged-in USB parts, without the Pi's own hubs."""
    parts = {}
    for device in Path("/sys/bus/usb/devices").glob("[0-9]*-*"):
        if ":" in device.name:
            continue
        try:
            parts[device.name] = (device / "product").read_text(errors="replace").strip()
        except OSError:
            parts[device.name] = "USB part"
    return parts


def has_started():
    state = subprocess.run(["systemctl", "is-system-running"], capture_output=True, text=True).stdout.strip()
    return state in ("running", "degraded")


class Status:
    def __init__(self):
        self.parts = usb_parts()
        self.started = False
        self.news, self.news_until = "", 0

    def text(self):
        parts = usb_parts()
        new = [parts[p] for p in parts.keys() - self.parts.keys()]
        gone = [self.parts[p] for p in self.parts.keys() - parts.keys()]
        self.parts = parts
        if new or gone:
            self.news = "Connected: " + ", ".join(new) if new else "Removed: " + ", ".join(gone)
            self.news_until = time.monotonic() + 10
        self.started = self.started or has_started()
        try:
            message = " ".join(MESSAGE.read_text(errors="replace").split())
        except OSError:
            message = ""
        if message:
            return message
        if time.monotonic() < self.news_until:
            return self.news
        return time.strftime("Ready · %H:%M") if self.started else "Starting..."


def wait_for_real_screen():
    """The Pi starts with a temporary screen and swaps it for the real one seconds later."""
    for _ in range(300):
        try:
            if (FB / "name").read_text().strip() == "vc4drmfb" and Path("/dev/fb0").exists():
                return
        except OSError:  # gone during the swap
            pass
        time.sleep(0.1)
    sys.exit("The screen driver did not start within 30 seconds.")


def draw(picture):
    with open("/dev/fb0", "r+b", buffering=0) as screen:
        screen.write(picture)


def make_message_file():
    """An empty message that the normal user may change."""
    MESSAGE.parent.mkdir(exist_ok=True)
    MESSAGE.write_text("")
    os.chown(MESSAGE, 1000, 1000)


def main():
    wait_for_real_screen()
    size = (FB / "virtual_size").read_text().strip()
    bits = (FB / "bits_per_pixel").read_text().strip()
    stride = (FB / "stride").read_text().strip()
    if (size, bits, stride) != (f"{WIDTH},{HEIGHT}", "16", str(LINE)):
        sys.exit(f"Screen is {size}, {bits} bit, {stride} bytes a line; the picture needs {WIDTH},{HEIGHT}, 16 bit. Is the screen plugged in?")
    name = gzip.decompress((HERE / "startup.rgb565.gz").read_bytes())
    letters = load_letters()
    make_message_file()
    status = Status()

    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    with open(f"/dev/tty{TTY}", "wb", buffering=0) as tty:
        try:
            subprocess.run(["chvt", str(TTY)], check=True)
            fcntl.ioctl(tty, KDSETMODE, KD_GRAPHICS)  # no text or cursor over the picture
            begin, last = time.monotonic(), None
            while True:
                elapsed = time.monotonic() - begin
                now = (status.text(), PLACES[int(elapsed // 60) % len(PLACES)])
                # In the first 10 seconds the text console may still clear the screen.
                if now != last or elapsed < 10:
                    draw(moved(with_text(name, now[0], letters), *now[1]))
                    last = now
                time.sleep(1)
        finally:
            fcntl.ioctl(tty, KDSETMODE, KD_TEXT)
            subprocess.run(["chvt", "1"])


if __name__ == "__main__":
    main()
