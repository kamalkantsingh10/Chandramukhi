"""Runs other programs for the hardware functions."""

import os
import subprocess
from pathlib import Path

from .errors import HardwareError


def run(*command, timeout=10):
    """Run a program to its end and return what it printed."""
    try:
        done = subprocess.run(command, capture_output=True, text=True, errors="replace", timeout=timeout, check=True)
    except FileNotFoundError as error:
        raise HardwareError(f"{command[0]} is missing. Is this running on the Pi?") from error
    except subprocess.TimeoutExpired as error:
        raise HardwareError(f"{' '.join(command)} did not answer.") from error
    except subprocess.CalledProcessError as error:
        raise HardwareError(f"{' '.join(command)} failed: {error.stderr.strip()}") from error
    return done.stdout


class Player:
    """A program that keeps running in the background, also after the Python program ends.

    It is a systemd user unit, so any program can find it again and stop it.
    """

    def __init__(self, name):
        self.unit = f"chandra-{name}.service"
        self.folder = Path(os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"))
        self.log = self.folder / f"chandra-{name}.log"

    def start(self, *command):
        self.stop()
        self.log.unlink(missing_ok=True)  # callers wait for words in the new log
        run(
            "systemd-run", "--user", "--quiet", "--collect", f"--unit={self.unit}",
            f"--property=StandardOutput=truncate:{self.log}", "--property=StandardError=inherit",
            *command,
        )

    def stop(self):
        if self.is_running():
            run("systemctl", "--user", "stop", self.unit)

    def is_running(self):
        return run("systemctl", "--user", "show", "-P", "ActiveState", self.unit).strip() in ("active", "activating")

    def output(self):
        try:
            return self.log.read_text(errors="replace")
        except OSError:
            return ""
