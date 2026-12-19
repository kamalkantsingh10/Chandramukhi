"""The radio stick: real FM and DAB+ stations from the antenna.

A station is a dictionary: id, name, band ("fm" or "dab"), channel (MHz or DAB+ block)
and strength (dB above the noise).
"""

import json
import re
import statistics
import subprocess
import time
import urllib.request
from pathlib import Path

from ._process import Player, run
from .errors import HardwareError

_DAB_CHANNELS = [f"{number}{letter}" for number in range(5, 13) for letter in "ABCD"] + [f"13{letter}" for letter in "ABCDEF"]
_DAB_SERVER = "http://127.0.0.1:7979"
_FM_STRONG_ENOUGH = 6  # dB above the noise
_SAVED = Path.home() / ".local/state/chandramukhi/stations.json"

# welle-cli reads a station name from its input after starting; an ended input makes it spin.
_PLAY_DAB = 'sleep infinity | exec welle-cli -T -c "$1" -p "$2"'
_PLAY_FM = 'rtl_fm -M wbfm -f "$1" - | exec aplay -q -t raw -f S16_LE -r 32000 -c 1'

_radio = Player("radio")


def scan(band):
    """Search for stations, remember them and return them. DAB+ takes about four minutes."""
    if band not in ("fm", "dab"):
        raise HardwareError('The band must be "fm" or "dab".')
    if _radio.is_running():
        raise HardwareError("The radio is playing. Stop it before scanning.")
    _check_stick()
    found = _scan_fm() if band == "fm" else _scan_dab()
    others = [station for station in stations() if station["band"] != band]
    _SAVED.parent.mkdir(parents=True, exist_ok=True)
    _SAVED.write_text(json.dumps(others + found, ensure_ascii=False, indent=1))
    return found


def stations():
    """List the stations from the last scan."""
    try:
        return json.loads(_SAVED.read_text())
    except FileNotFoundError:
        return []


def play(station):
    """Play a station through the speaker. Give its id, or the station itself."""
    wanted = station["id"] if isinstance(station, dict) else station
    station = next((known for known in stations() if known["id"] == wanted), None)
    if station is None:
        raise HardwareError(f"The last scan found no station {wanted}.")
    _check_stick()
    if station["band"] == "dab":
        _radio.start("sh", "-c", _PLAY_DAB, "radio", station["channel"], station["name"])
        started = "PCM rate"
    else:
        _radio.start("sh", "-c", _PLAY_FM, "radio", f"{station['channel']}M")
        started = "Output at"
    _remember_playing(station)
    end = time.monotonic() + 20
    while started not in _radio.output():
        if time.monotonic() > end or not _radio.is_running():
            _radio.stop()
            raise HardwareError(f"{station['name']} cannot be received now.")
        time.sleep(0.2)


def stop():
    """Stop the radio."""
    _radio.stop()


def now_playing():
    """Return the text the station sends, such as the song, or None. FM sends none here."""
    if not _radio.is_running():
        return None
    texts = re.findall(r"^DLS: (.*)$", _radio.output(), re.MULTILINE)
    return texts[-1].strip() or None if texts else None


def status():
    """Return the station that is playing and its signal strength at the last scan."""
    if not _radio.is_running():
        return {"playing": False, "station": None, "strength": None}
    station = json.loads(_playing_file().read_text())
    return {"playing": True, "station": station["name"], "strength": station["strength"]}


def _playing_file():
    return _radio.folder / "chandra-radio.json"


def _remember_playing(station):
    _playing_file().write_text(json.dumps(station))


def _check_stick():
    for product in Path("/sys/bus/usb/devices").glob("*/idProduct"):
        if product.read_text().strip() == "2838" and (product.parent / "idVendor").read_text().strip() == "0bda":
            return
    raise HardwareError("The radio stick is not plugged in.")


def _station(name, band, channel, strength):
    readable = name.strip().strip("!#+").strip()
    slug = re.sub(r"[^\w]+", "-", readable.lower()).strip("-")
    return {"id": slug, "name": name, "band": band, "channel": channel, "strength": round(strength, 1)}


def _scan_fm():
    table = run("rtl_power", "-f", "87.5M:108M:25k", "-i", "8", "-1", "-g", "30", "-", timeout=60)
    return _fm_stations(table)


def _fm_stations(table):
    """Find stations in rtl_power's table: date, time, low Hz, high Hz, step, samples, dB, dB, ..."""
    levels = []
    for line in table.splitlines():
        fields = line.split(", ")
        low, step = float(fields[2]), float(fields[4])
        levels += [(low + i * step, float(level)) for i, level in enumerate(fields[6:])]
    # One value per 100 kHz, averaged over the width of a station.
    strength = {}
    for tenth in range(875, 1081):
        near = [level for hertz, level in levels if abs(hertz - tenth * 1e5) <= 75e3]
        if near:
            strength[tenth] = statistics.mean(near)
    if not strength:
        raise HardwareError("The radio stick gave no measurements.")
    noise = statistics.median(strength.values())
    return [
        _station(f"FM {tenth / 10}", "fm", f"{tenth / 10}", level - noise)
        for tenth, level in strength.items()
        if level - noise > _FM_STRONG_ENOUGH and level == max(strength.get(near, level) for near in range(tenth - 2, tenth + 3))
    ]


def _scan_dab():
    try:
        server = subprocess.Popen(
            ["welle-cli", "-T", "-c", _DAB_CHANNELS[0], "-w", _DAB_SERVER.rpartition(":")[2]],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError as error:
        raise HardwareError("welle-cli is missing. Is this running on the Pi?") from error
    try:
        end = time.monotonic() + 15
        while _dab_state() is None:
            if time.monotonic() > end or server.poll() is not None:
                raise HardwareError("The DAB+ program did not start.")
            time.sleep(0.2)
        return [station for channel in _DAB_CHANNELS for station in _scan_dab_channel(channel)]
    finally:
        server.terminate()
        try:
            server.wait(10)
        except subprocess.TimeoutExpired:
            server.kill()


def _scan_dab_channel(channel):
    request = urllib.request.Request(f"{_DAB_SERVER}/channel", data=channel.encode(), method="POST")
    try:
        urllib.request.urlopen(request, timeout=10).close()
    except OSError as error:
        raise HardwareError(f"The DAB+ program stopped at channel {channel}.") from error
    start = changed = time.monotonic()
    names, strength = [], 0
    while time.monotonic() - start < 15:
        time.sleep(0.5)
        state = _dab_state() or {"services": [], "demodulator": {"snr": 0}}
        now = [service["label"]["label"].strip() for service in state["services"]]
        strength = state["demodulator"]["snr"]
        if now != names:
            names, changed = now, time.monotonic()
        if not names and time.monotonic() - start > 5:
            break  # nothing on this channel
        if names and all(names) and time.monotonic() - changed > 3:
            break  # the list is complete
    return [_station(name, "dab", channel, strength) for name in names if name]


def _dab_state():
    try:
        with urllib.request.urlopen(f"{_DAB_SERVER}/mux.json", timeout=3) as answer:
            return json.load(answer)
    except (OSError, ValueError):
        return None
