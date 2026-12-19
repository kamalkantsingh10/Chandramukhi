import json
import unittest
from unittest.mock import patch

from chandra.hardware import HardwareError, bluetooth

PHONE = "/org/bluez/hci0/dev_00_11_22_33_44_55"


def value(kind, data):
    return {"type": kind, "data": data}


def answer(connected=True, player=None):
    """Looks like busctl's answer."""
    objects = {
        "/org/bluez/hci0": {"org.bluez.Adapter1": {"Pairable": value("b", False)}},
        PHONE: {"org.bluez.Device1": {
            "Alias": value("s", "My phone"), "Paired": value("b", True), "Connected": value("b", connected)}},
        PHONE + "6": {"org.bluez.Device1": {
            "Alias": value("s", "Stranger"), "Paired": value("b", False), "Connected": value("b", False)}},
    }
    if player:
        objects[PHONE + "/player0"] = {"org.bluez.MediaPlayer1": {
            "Status": value("s", player), "Track": value("a{sv}", {"Title": value("s", "Blame"), "Artist": value("s", "")})}}
    return json.dumps({"type": "a{oa{sa{sv}}}", "data": [objects]})


class BluetoothTest(unittest.TestCase):
    def bluez(self, **state):
        patcher = patch.object(bluetooth, "run", return_value=answer(**state))
        self.addCleanup(patcher.stop)
        return patcher.start()

    def test_playing(self):
        self.bluez(player="playing")
        self.assertEqual(bluetooth.status(), {"connected": "My phone", "playing": True, "song": "Blame", "artist": None})

    def test_connected_without_music_app(self):
        self.bluez()
        self.assertEqual(bluetooth.status()["playing"], False)
        with self.assertRaisesRegex(HardwareError, "no music app"):
            bluetooth.play()

    def test_nobody_connected(self):
        self.bluez(connected=False)
        self.assertIsNone(bluetooth.status()["connected"])
        with self.assertRaisesRegex(HardwareError, "No phone"):
            bluetooth.next()

    def test_only_paired_devices_are_listed_and_forgotten(self):
        run = self.bluez()
        self.assertEqual(bluetooth.devices(), ["My phone"])
        with self.assertRaises(HardwareError):
            bluetooth.forget("Stranger")
        bluetooth.forget("My phone")
        self.assertEqual(run.call_args.args[-3:], ("RemoveDevice", "o", PHONE))


if __name__ == "__main__":
    unittest.main()
