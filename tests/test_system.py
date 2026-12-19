import unittest
from unittest.mock import patch

from chandra.hardware import HardwareError, system


class StatusTest(unittest.TestCase):
    def status(self, throttled):
        answers = {"get_throttled": f"throttled={throttled}\n", "measure_temp": "temp=36.2'C\n"}
        with (
            patch.object(system, "_run", lambda _, question: answers[question]),
            patch.object(system, "_free_gb", return_value=1.0),
        ):
            return system.status()

    def warnings(self, throttled):
        now = self.status(throttled)
        return [name for name, value in now.items() if value is True]

    def test_healthy(self):
        self.assertEqual(self.warnings("0x0"), [])
        self.assertEqual(self.status("0x0")["temperature_c"], 36.2)

    def test_low_voltage_now(self):  # seen on the real Pi with a weak charger
        self.assertEqual(
            self.warnings("0x50005"),
            ["low_voltage", "low_voltage_since_start", "slowed_down", "slowed_down_since_start"],
        )

    def test_low_voltage_earlier(self):
        self.assertEqual(self.warnings("0x50000"), ["low_voltage_since_start", "slowed_down_since_start"])

    def test_missing_tool_is_readable(self):
        with self.assertRaisesRegex(HardwareError, "running on the Pi"):
            system._run("no-such-tool")


if __name__ == "__main__":
    unittest.main()
