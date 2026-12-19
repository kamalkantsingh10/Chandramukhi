"""Keeps the pairing window open: python3 _pairing.py SECONDS

Started by bluetooth.open_pairing. The window closes after one new phone, when the time is
over, or when this program is stopped. Bluetooth itself also ends it after the same time.
"""

import signal
import sys

import dbus
import dbus.mainloop.glib
import dbus.service
from gi.repository import GLib

BLUEZ = "org.bluez"
ADAPTER = "/org/bluez/hci0"
AGENT = "/org/chandramukhi/agent"
DEVICE = "org.bluez.Device1"
PROPERTIES = "org.freedesktop.DBus.Properties"
MUSIC_SERVICES = {"0000110a", "0000110c", "0000110d", "0000110e"}  # music and its remote control


class Refused(dbus.DBusException):
    _dbus_error_name = "org.bluez.Error.Rejected"


class Agent(dbus.service.Object):
    """Answers Bluetooth's questions while the window is open. She has no keys to type a code."""

    @dbus.service.method("org.bluez.Agent1", in_signature="o")
    def RequestAuthorization(self, device):
        pass  # returning means yes

    @dbus.service.method("org.bluez.Agent1", in_signature="ou")
    def RequestConfirmation(self, device, passkey):
        pass

    @dbus.service.method("org.bluez.Agent1", in_signature="os")
    def AuthorizeService(self, device, uuid):
        if uuid[:8].lower() not in MUSIC_SERVICES:
            raise Refused("only music")

    @dbus.service.method("org.bluez.Agent1")
    def Cancel(self):
        pass

    @dbus.service.method("org.bluez.Agent1")
    def Release(self):
        pass


def main(seconds):
    dbus.mainloop.glib.DBusGMainLoop(set_as_default=True)
    bus = dbus.SystemBus()
    loop = GLib.MainLoop()
    adapter = dbus.Interface(bus.get_object(BLUEZ, ADAPTER), PROPERTIES)
    manager = dbus.Interface(bus.get_object(BLUEZ, "/org/bluez"), "org.bluez.AgentManager1")

    def changed(interface, values, _, path):
        if interface == DEVICE and values.get("Paired"):
            device = dbus.Interface(bus.get_object(BLUEZ, path), PROPERTIES)
            device.Set(DEVICE, "Trusted", True)  # may reconnect at any time
            print("paired", device.Get(DEVICE, "Alias"), flush=True)
            GLib.timeout_add_seconds(3, loop.quit)  # let the phone finish connecting

    def set_adapter(name, value):
        adapter.Set("org.bluez.Adapter1", name, value)

    bus.add_signal_receiver(changed, "PropertiesChanged", PROPERTIES, BLUEZ, path_keyword="path")
    agent = Agent(bus, AGENT)
    manager.RegisterAgent(AGENT, "NoInputNoOutput")
    try:
        manager.RequestDefaultAgent(AGENT)
        set_adapter("PairableTimeout", dbus.UInt32(seconds))
        set_adapter("DiscoverableTimeout", dbus.UInt32(seconds))
        set_adapter("Pairable", True)
        set_adapter("Discoverable", True)
        print("open", flush=True)
        GLib.timeout_add_seconds(seconds, loop.quit)
        GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGTERM, loop.quit)
        loop.run()
    finally:
        set_adapter("Discoverable", False)
        set_adapter("Pairable", False)
        manager.UnregisterAgent(AGENT)
        agent.remove_from_connection()
        print("closed", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
