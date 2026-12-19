import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from chandra.hardware import HardwareError, tuner


class TunerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for name, value in (("_SAVED", Path(folder.name) / "new/stations.json"), ("_check_stick", lambda: None)):
            patcher = patch.object(tuner, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_readable_ids(self):  # names as sent by the stations
        for name, wanted in (("!RADIO 24", "radio-24"), ("Rete Tre+", "rete-tre"), ("!80/90 FLASHBACK", "80-90-flashback"), ("RADIO TOP +", "radio-top")):
            self.assertEqual(tuner._station(name, "dab", "7D", 14)["id"], wanted)

    def test_fm_station_found_once(self):
        steps = [(87.5e6 + i * 25e3) for i in range(820)]
        levels = [0 if abs(hertz - 90.3e6) < 80e3 else -20 for hertz in steps]
        table = "2026-12-19, 17:00:00, 87500000, 108000000, 25000.00, 100, " + ", ".join(map(str, levels))
        self.assertEqual([station["id"] for station in tuner._fm_stations(table)], ["fm-90-3"])

    def test_scan_keeps_the_other_band(self):
        fm, dab = tuner._station("FM 90.3", "fm", "90.3", 14), tuner._station("!RADIO 24", "dab", "7D", 14)
        with patch.object(tuner._radio, "is_running", return_value=False):
            with patch.object(tuner, "_scan_fm", return_value=[fm]):
                tuner.scan("fm")
            with patch.object(tuner, "_scan_dab", return_value=[dab]):
                tuner.scan("dab")
        self.assertEqual(tuner.stations(), [fm, dab])

    def test_unknown_station(self):
        with self.assertRaisesRegex(HardwareError, "no station srf-3"):
            tuner.play("srf-3")


if __name__ == "__main__":
    unittest.main()
