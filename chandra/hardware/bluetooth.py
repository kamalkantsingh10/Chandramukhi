"""The Pi's own Bluetooth: she is a speaker for a phone, tablet or laptop."""

import json
import threading
import time
from pathlib import Path

from ._process import Player, run
from .errors import HardwareError

_ADAPTER = "/org/bluez/hci0"
_pairing = Player("pairing")


def open_pairing(seconds=120):
    """Let a new phone find "Chandramukhi" and pair, for a short time. Closes after one phone."""
    if not 1 <= seconds <= 600:
        raise HardwareError("Pairing can be open for 1 to 600 seconds.")
    _objects()  # a readable error if Bluetooth is off
    _pairing.start("/usr/bin/python3", str(Path(__file__).with_name("_pairing.py")), str(int(seconds)))
    end = time.monotonic() + 10
    while "open" not in _pairing.output():
        if time.monotonic() > end or not _pairing.is_running():
            _pairing.stop()
            raise HardwareError(f"Pairing did not open: {_pairing.output().strip()[-200:]}")
        time.sleep(0.1)


def close_pairing():
    """End pairing at once."""
    _pairing.stop()


def devices():
    """List the names of the paired devices."""
    return [device["Alias"] for _, device in _paired(_objects())]


def forget(device):
    """Remove a paired device. It must pair again to connect."""
    for path, known in _paired(_objects()):
        if known["Alias"] == device:
            _call(_ADAPTER, "org.bluez.Adapter1", "RemoveDevice", "o", path)
            return
    raise HardwareError(f"No paired device is called {device}.")


def play():
    """Start the music on the connected phone."""
    _tell_phone("Play")


def pause():
    """Pause the music on the phone."""
    _tell_phone("Pause")


def next():
    """Skip to the next song on the phone."""
    _tell_phone("Next")


def status():
    """Return what the phone is doing."""
    return _status(_objects())


def on_change(callback):
    """Call callback(status) when a phone connects, disconnects, plays, pauses or changes song."""

    def watch(before):
        while True:
            time.sleep(1)
            try:
                now = status()
            except HardwareError:  # Bluetooth is restarting
                continue
            if now != before:
                before = now
                callback(now)

    threading.Thread(target=watch, args=(status(),), daemon=True).start()


def _status(objects):
    connected = _connected(objects)
    if connected is None:
        return {"connected": None, "playing": False, "song": None, "artist": None}
    path, device = connected
    player = _below(objects, path, "org.bluez.MediaPlayer1")
    transport = _below(objects, path, "org.bluez.MediaTransport1")
    track = player[1].get("Track", {}) if player else {}
    if player and "Status" in player[1]:
        playing = player[1]["Status"] == "playing"
    else:
        playing = bool(transport) and transport[1].get("State") == "active"
    return {
        "connected": device["Alias"],
        "playing": playing,
        "song": track.get("Title") or None,
        "artist": track.get("Artist") or None,
    }


def _tell_phone(action):
    objects = _objects()
    connected = _connected(objects)
    if connected is None:
        raise HardwareError("No phone is connected.")
    player = _below(objects, connected[0], "org.bluez.MediaPlayer1")
    if player is None:
        raise HardwareError(f"{connected[1]['Alias']} has no music app open.")
    _call(player[0], "org.bluez.MediaPlayer1", action)


def _paired(objects):
    return [
        (path, parts["org.bluez.Device1"])
        for path, parts in objects.items()
        if parts.get("org.bluez.Device1", {}).get("Paired")
    ]


def _connected(objects):
    found = [(path, device) for path, device in _paired(objects) if device["Connected"]]
    return found[0] if found else None


def _below(objects, device_path, interface):
    """The first object of this kind that belongs to the device."""
    for path, parts in objects.items():
        if path.startswith(device_path + "/") and interface in parts:
            return path, parts[interface]
    return None


def _objects():
    """Everything Bluetooth knows now: {path: {interface: {property: value}}}."""
    answer = json.loads(_call("/", "org.freedesktop.DBus.ObjectManager", "GetManagedObjects"))
    objects = {
        path: {interface: _plain(values) for interface, values in parts.items()}
        for path, parts in answer["data"][0].items()
    }
    if _ADAPTER not in objects:
        raise HardwareError("The Pi's Bluetooth is off.")
    return objects


def _plain(values):
    """Turn busctl's {"Alias": {"type": "s", "data": "Phone"}} into {"Alias": "Phone"}."""
    return {
        name: _plain(value["data"]) if value["type"] == "a{sv}" else value["data"]
        for name, value in values.items()
    }


def _call(path, interface, method, *arguments):
    return run("busctl", "--json=short", "--timeout=8", "call", "org.bluez", path, interface, method, *arguments)
