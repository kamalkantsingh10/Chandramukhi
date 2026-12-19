#!/usr/bin/env bash
# Sets up the sound path on the Pi:  sudo deploy/sound/install.sh
set -euo pipefail
cd "$(dirname "$0")"
VERSION=4.1.3
SHA256=d9a17092923ebfe5d20a770c6b6a7eb2268f9700f999bf604b9db09f518aca5a   # from the GitHub release

if [[ $(camilladsp --version 2>/dev/null) != "CamillaDSP $VERSION "* ]]; then
  tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
  curl -fsSL -o "$tmp/c.tar.gz" \
    "https://github.com/HEnquist/camilladsp/releases/download/v$VERSION/camilladsp-linux-aarch64.tar.gz"
  echo "$SHA256  $tmp/c.tar.gz" | sha256sum -c --quiet
  tar xzf "$tmp/c.tar.gz" -C "$tmp" --no-same-owner camilladsp
  install -m 755 "$tmp/camilladsp" /usr/local/bin/camilladsp
fi

command -v amixer >/dev/null || apt-get install -y -qq alsa-utils
python3 -c "import websocket" 2>/dev/null || apt-get install -y -qq python3-websocket   # to control CamillaDSP

echo snd-aloop > /etc/modules-load.d/chandramukhi-sound.conf
echo "options snd-aloop id=Loopback pcm_substreams=1" > /etc/modprobe.d/chandramukhi-sound.conf
modprobe snd-aloop
install -D -m 644 camilladsp.yml /etc/chandramukhi/camilladsp.yml
install -m 644 asound.conf /etc/asound.conf
install -m 644 camilladsp.service /etc/systemd/system/camilladsp.service
camilladsp --check /etc/chandramukhi/camilladsp.yml
systemctl daemon-reload
systemctl enable camilladsp.service
systemctl restart camilladsp.service
