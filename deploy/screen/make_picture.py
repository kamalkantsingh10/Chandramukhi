"""Draw the startup picture: her name, white on black (laptop only; needs Pillow).

python3 deploy/screen/make_picture.py
"""
import gzip
import struct
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
HERE = Path(__file__).parent

img = Image.new("RGB", (W, H))
font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", 170)
ImageDraw.Draw(img).text((W // 2, H // 2), "Chandramukhi", font=font, fill="white", anchor="mm")
img.save(HERE / "startup.png")

# The Pi's screen memory uses 16 bits a pixel.
raw = b"".join(struct.pack("<H", r >> 3 << 11 | g >> 2 << 5 | b >> 3) for r, g, b in img.getdata())
(HERE / "startup.rgb565.gz").write_bytes(gzip.compress(raw, mtime=0))

# Letters for the changing line under her name, so the Pi needs no drawing library.
# Each letter: its width, then one brightness byte per pixel, row by row.
LETTER_H = 80
small = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf", 54)
letters = bytearray()
for code in [*range(32, 127), *range(160, 256)]:
    width = max(1, round(small.getlength(chr(code))))
    cell = Image.new("L", (width, LETTER_H))
    ImageDraw.Draw(cell).text((0, 60), chr(code), font=small, fill=190, anchor="ls")
    letters += struct.pack("<BB", code, width) + cell.tobytes()
(HERE / "letters.gz").write_bytes(gzip.compress(bytes(letters), mtime=0))
