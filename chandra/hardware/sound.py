"""The amplifier and the speaker. Every sound, from any source, goes through here.

Volume, bass and treble are changed only in CamillaDSP, the program between all the
sources and the amplifier.
"""

import array
import json
import math
import socket
import subprocess
import time
from pathlib import Path

from ._process import Player
from .errors import HardwareError

_CAMILLADSP = "ws://127.0.0.1:1234"
_QUIETEST_DB = -50  # 1 % volume is about this; 100 % is 0 dB
_SILENT_DB = -100
_DUCK_DB = -15
_TONE_LEVEL = 0.1  # -20 dB
_RATE = 48000

_file = Player("file")
_mpv_socket = _file.folder / "chandra-file.socket"


def is_ready():
    """Tell whether the amplifier is found."""
    return Path("/proc/asound/DigiAMP").exists()


def mute():
    """Silence the amplifier at once."""
    _ask({"SetMute": True})


def unmute():
    """Switch the sound back on."""
    _ask({"SetMute": False})


def play_file(path):
    """Play a sound file."""
    path = Path(path).expanduser().resolve()
    if not path.is_file():
        raise HardwareError(f"There is no sound file {path}.")
    _mpv_socket.unlink(missing_ok=True)
    _file.start(
        "mpv", "--no-config", "--no-video", "--no-terminal", "--ao=alsa",
        f"--input-ipc-server={_mpv_socket}", "--", str(path),
    )
    end = time.monotonic() + 5
    while not _mpv_socket.exists():
        if time.monotonic() > end or not _file.is_running():
            raise HardwareError(f"{path.name} did not start playing.")
        time.sleep(0.05)


def play_tone(frequency, seconds):
    """Play a quiet test tone, to check the woofer and tweeter. Returns when it has ended."""
    if not 20 <= frequency <= 20000:
        raise HardwareError("The frequency must be 20 to 20000 Hz.")
    if not 0 < seconds <= 60:
        raise HardwareError("The tone can last up to 60 seconds.")
    command = ["aplay", "-q", "-t", "raw", "-f", "S16_LE", "-r", str(_RATE), "-c", "1"]
    try:
        subprocess.run(command, input=_tone(frequency, seconds), capture_output=True, timeout=seconds + 10, check=True)
    except FileNotFoundError as error:
        raise HardwareError("aplay is missing. Is this running on the Pi?") from error
    except subprocess.TimeoutExpired as error:
        raise HardwareError("The tone did not finish.") from error
    except subprocess.CalledProcessError as error:
        raise HardwareError(f"The tone did not play: {error.stderr.decode(errors='replace').strip()}") from error


def pause():
    """Pause the file that is playing."""
    _tell_file("set_property", "pause", True)


def resume():
    """Continue the paused file."""
    _tell_file("set_property", "pause", False)


def stop():
    """End the file that is playing."""
    _file.stop()


def set_volume(percent):
    """Set the volume for every source, 0 to 100."""
    _check(percent, 0, 100, "The volume")
    _ask({"SetVolume": _percent_to_db(percent)})


def set_bass(level):
    """Set the bass, -3 to +6 dB."""
    _set_tone_control("bass", level)


def set_treble(level):
    """Set the treble, -3 to +6 dB."""
    _set_tone_control("treble", level)


def duck(on):
    """Lower the music while she speaks or listens (True), or bring it back smoothly (False)."""
    _ask({"SetFaderVolume": [1, _DUCK_DB if on else 0]})


def status():
    """Return the current sound settings."""
    filters = json.loads(_ask("GetConfigJson"))["filters"]
    return {
        "volume": _db_to_percent(_ask("GetVolume")),
        "bass": filters["bass"]["parameters"]["gain"],
        "treble": filters["treble"]["parameters"]["gain"],
        "muted": _ask("GetMute"),
        "ducked": _ask("GetFaders")[1]["volume"] < 0,
        "file": Path(_tell_file("get_property", "path")).name if _file.is_running() else None,
    }


def _set_tone_control(name, level):
    _check(level, -3, 6, f"The {name}")
    _ask({"PatchConfig": {"filters": {name: {"parameters": {"gain": level}}}}})


def _check(value, lowest, highest, name):
    if not lowest <= value <= highest:
        raise HardwareError(f"{name} must be {lowest} to {highest}.")


def _percent_to_db(percent):
    return _SILENT_DB if percent == 0 else _QUIETEST_DB * (1 - percent / 100)


def _db_to_percent(db):
    return max(0, round(100 * (1 - db / _QUIETEST_DB)))


def _tone(frequency, seconds):
    """A sine wave that fades in and out, so it does not click."""
    count = int(_RATE * seconds)
    fade = min(_RATE // 50, count // 2) or 1
    return array.array("h", (
        int(32767 * _TONE_LEVEL * min(1, i / fade, (count - i) / fade) * math.sin(2 * math.pi * frequency * i / _RATE))
        for i in range(count)
    )).tobytes()


def _ask(question):
    """Ask CamillaDSP something. Answers look like {"GetVolume": {"result": "Ok", "value": -40.0}}."""
    import websocket  # only on the Pi

    try:
        connection = websocket.create_connection(_CAMILLADSP, timeout=3)
        try:
            connection.send(json.dumps(question))
            answer = json.loads(connection.recv())
        finally:
            connection.close()
    except (OSError, websocket.WebSocketException) as error:
        raise HardwareError(f"The sound program (CamillaDSP) does not answer: {error}") from error
    (content,) = answer.values()
    if content.get("result") != "Ok":
        raise HardwareError(f"The sound program (CamillaDSP) refused: {content}")
    return content.get("value")


def _tell_file(*command):
    """Send a command to the program that plays the file."""
    try:
        with socket.socket(socket.AF_UNIX) as connection:
            connection.settimeout(3)
            connection.connect(str(_mpv_socket))
            connection.sendall(json.dumps({"command": command, "request_id": 1}).encode() + b"\n")
            for line in connection.makefile():
                answer = json.loads(line)
                if answer.get("request_id") == 1:
                    if answer["error"] != "success":
                        raise HardwareError(f"The player refused: {answer['error']}")
                    return answer.get("data")
    except OSError as error:
        raise HardwareError("No file is playing.") from error
    raise HardwareError("No file is playing.")
