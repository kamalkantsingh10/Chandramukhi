"""Measures the real crossover with test tones, without any speaker or sound card.

Run on the Pi:  python3 deploy/sound/check_crossover.py
"""

import array
import math
import pathlib
import subprocess
import sys
import tempfile
import wave

import yaml

RATE = 48000
CONFIG = pathlib.Path(__file__).with_name("camilladsp.yml")
# tone in Hz: (lowest, highest) allowed level in dB for the woofer, then for the tweeter
EXPECTED = {
    50: ((-1, 1), (-200, -60)),
    500: ((-1, 1), (-200, -60)),
    1300: ((-1, 1), (-200, -30)),  # the tweeter's own resonance
    3500: ((-7, -5), (-7, -5)),
    10000: ((-200, -30), (-1, 1)),
}


def measure(tone, folder, level_db=-20):
    """Return the level of woofer and tweeter, relative to the tone that goes in."""
    peak = 10 ** (level_db / 20) * (2**31 - 1)
    samples = array.array("i")
    for n in range(RATE * 2):
        samples.extend([int(peak * math.sin(2 * math.pi * tone * n / RATE))] * 2)
    with wave.open(str(folder / "in.wav"), "wb") as file:
        file.setparams((2, 4, RATE, 0, "NONE", ""))
        file.writeframes(samples.tobytes())

    config = yaml.safe_load(CONFIG.read_text())
    config["devices"].pop("enable_rate_adjust")
    config["devices"]["capture"] = {"type": "WavFile", "filename": str(folder / "in.wav")}
    config["devices"]["playback"] = {
        "type": "File", "filename": str(folder / "out.raw"), "channels": 2, "format": "S32_LE",
    }
    (folder / "test.yml").write_text(yaml.safe_dump(config))
    subprocess.run(["camilladsp", "-l", "error", "--gain=0", str(folder / "test.yml")], check=True, timeout=60)

    out = array.array("i")
    out.frombytes((folder / "out.raw").read_bytes())
    levels = []
    for channel in (0, 1):
        steady = out[channel::2][RATE // 2 : RATE * 3 // 2]
        rms = math.sqrt(sum(s * s for s in steady) / len(steady))
        levels.append(20 * math.log10(max(rms, 1) / (peak / math.sqrt(2))))
    return levels


if __name__ == "__main__":
    ok = True
    print("   Tone     Woofer    Tweeter")
    with tempfile.TemporaryDirectory() as name:
        folder = pathlib.Path(name)
        for tone, limits in EXPECTED.items():
            levels = measure(tone, folder)
            good = all(low <= level <= high for level, (low, high) in zip(levels, limits))
            ok &= good
            print(f"{tone:6} Hz {levels[0]:7.1f} dB {levels[1]:7.1f} dB  {'ok' if good else 'WRONG'}")
        # A full-scale tone must not get past the tweeter's limit of -12 dB.
        loud = measure(10000, folder, level_db=0)[1]
        ok &= loud <= -9
        print(f"Loudest tweeter signal: {loud:.1f} dB  {'ok' if loud <= -9 else 'WRONG'}")
    sys.exit(0 if ok else "The crossover is not safe. Do not connect the speaker.")
