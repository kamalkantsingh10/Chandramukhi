#!/bin/bash
# Make the Pi a Bluetooth speaker: sudo bash deploy/bluetooth/install.sh
set -euo pipefail
DEBIAN_FRONTEND=noninteractive apt-get install -y -q --no-install-recommends bluez-alsa-utils python3-dbus python3-gi

# Only receive music: no calls, no sending to headphones.
install -d /etc/systemd/system/bluealsa.service.d /etc/systemd/system/bluealsa-aplay.service.d
cat > /etc/systemd/system/bluealsa.service.d/chandramukhi.conf <<'EOF'
[Service]
ExecStart=
ExecStart=/usr/bin/bluealsa -S -p a2dp-sink
EOF
# Play into the shared sound path, one phone at a time. The phone's slider works in software.
cat > /etc/systemd/system/bluealsa-aplay.service.d/chandramukhi.conf <<'EOF'
[Unit]
After=bluealsa.service camilladsp.service

[Service]
ExecStart=
ExecStart=/usr/bin/bluealsa-aplay -S --pcm=default --volume=software --single-audio
EOF

# Phones show her as a loudspeaker.
if ! grep -q '^Class' /etc/bluetooth/main.conf; then
    sed -i '0,/^\[General\]/s//[General]\nClass = 0x240414/' /etc/bluetooth/main.conf
fi
systemctl daemon-reload
systemctl restart bluetooth bluealsa bluealsa-aplay
busctl --timeout=10 set-property org.bluez /org/bluez/hci0 org.bluez.Adapter1 Alias s Chandramukhi
