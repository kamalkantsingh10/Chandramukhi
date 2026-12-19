import array
import unittest
from unittest.mock import patch

from chandra.hardware import HardwareError, sound


class SoundTest(unittest.TestCase):
    def test_volume_there_and_back(self):
        for percent in (0, 1, 20, 30, 55, 100):
            self.assertEqual(sound._db_to_percent(sound._percent_to_db(percent)), percent)
        self.assertEqual(sound._percent_to_db(100), 0)
        self.assertEqual(sound._percent_to_db(30), -35)  # where the bass lift starts in camilladsp.yml

    def test_wrong_values_change_nothing(self):
        with patch.object(sound, "_ask") as ask:
            for action, value in ((sound.set_volume, 101), (sound.set_volume, -1), (sound.set_bass, 7), (sound.set_treble, -4)):
                with self.assertRaises(HardwareError):
                    action(value)
            ask.assert_not_called()

    def test_tone_is_quiet_and_fades(self):
        tone = array.array("h", sound._tone(1000, 0.5))
        self.assertEqual(len(tone), 24000)
        self.assertAlmostEqual(max(tone), 3276, delta=10)
        self.assertLess(max(map(abs, tone[:20])), 100)
        self.assertLess(max(map(abs, tone[-20:])), 100)


if __name__ == "__main__":
    unittest.main()
