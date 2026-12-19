"""The Raspberry Pi itself."""

import shutil
import time

from ._process import run as _run
from .errors import HardwareError

# Bits of `vcgencmd get_throttled`. The same bit + 16 means "has happened since the start".
_LOW_VOLTAGE = 1 << 0
_SLOWED_DOWN = 1 << 1 | 1 << 2 | 1 << 3  # speed capped, throttled, temperature limit


def status():
    """Check how the Pi is doing."""
    flags = int(_vcgencmd("get_throttled"), 16)
    since_start = flags >> 16
    return {
        "temperature_c": float(_vcgencmd("measure_temp").removesuffix("'C")),
        "low_voltage": bool(flags & _LOW_VOLTAGE),
        "low_voltage_since_start": bool(since_start & _LOW_VOLTAGE),
        "slowed_down": bool(flags & _SLOWED_DOWN),
        "slowed_down_since_start": bool(since_start & _SLOWED_DOWN),
        "free_system_gb": _free_gb("/"),
        "free_music_gb": _free_gb("/data"),
        "uptime_minutes": int(time.clock_gettime(time.CLOCK_BOOTTIME) // 60),
    }


def restart():
    """Restart the Pi safely."""
    _run("sudo", "-n", "systemctl", "reboot")


def shutdown():
    """Shut the Pi down safely. Use it before unplugging the power."""
    _run("sudo", "-n", "systemctl", "poweroff")


def _free_gb(path):
    try:
        return round(shutil.disk_usage(path).free / 1e9, 1)
    except OSError as error:
        raise HardwareError(f"Cannot read the free space on {path}: {error}") from error


def _vcgencmd(question):
    """Answers look like `temp=36.2'C`; return the part after the equals sign."""
    return _run("vcgencmd", question).strip().partition("=")[2]
