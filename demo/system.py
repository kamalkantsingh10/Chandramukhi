"""Shows the Raspberry Pi working.

python3 -m demo.system            show how the Pi is doing
python3 -m demo.system restart    restart it safely
python3 -m demo.system shutdown   shut it down safely
"""

import argparse

from chandra.hardware import system


def show_status():
    now = system.status()
    print(f"Temperature      {now['temperature_c']} °C")
    print(f"Power            {describe(now['low_voltage'], now['low_voltage_since_start'], 'LOW VOLTAGE')}")
    print(f"Speed            {describe(now['slowed_down'], now['slowed_down_since_start'], 'SLOWED DOWN')}")
    print(f"Free for system  {now['free_system_gb']} GB")
    print(f"Free for music   {now['free_music_gb']} GB")
    print(f"Running for      {now['uptime_minutes']} minutes")


def describe(now, since_start, problem):
    if now:
        return problem
    return f"fine now, but {problem} since the start" if since_start else "fine"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Shows the Raspberry Pi working.")
    parser.add_argument("action", nargs="?", default="status", choices=["status", "restart", "shutdown"])
    action = parser.parse_args().action
    if action == "status":
        show_status()
    elif action == "restart":
        print("Restarting...")
        system.restart()
    else:
        print("Shutting down. Unplug the power when the light is red.")
        system.shutdown()
