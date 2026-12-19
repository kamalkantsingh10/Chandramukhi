#!/bin/bash
# Install the radio stick's software on the Pi: sudo bash deploy/radio/install.sh
#
# The stick is an RTL-SDR Blog V4L. Debian's driver does not know it and receives nothing,
# so the maker's driver is built and put in /usr/local, where programs find it first.
# Undo: sudo rm /usr/local/lib/aarch64-linux-gnu/librtlsdr* /usr/local/bin/rtl_* && sudo ldconfig
set -euo pipefail
SOURCE=https://github.com/rtlsdrblog/rtl-sdr-blog.git
VERSION=81c394da3c97542734d16899d8b34c2fb62d76ba  # 10 December 2026
LIB=/usr/local/lib/aarch64-linux-gnu

export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -y -q --no-install-recommends rtl-sdr welle.io \
    git ca-certificates build-essential cmake pkg-config libusb-1.0-0-dev

# The Pi's own TV driver would grab the stick first.
echo "blacklist dvb_usb_rtl28xxu" > /etc/modprobe.d/chandramukhi-radio.conf
modprobe -r dvb_usb_rtl28xxu 2>/dev/null || true

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone -q "$SOURCE" "$work/source"
git -C "$work/source" checkout -q "$VERSION"
cmake -S "$work/source" -B "$work/build" -DCMAKE_INSTALL_PREFIX=/usr/local \
    -DCMAKE_INSTALL_LIBDIR=lib/aarch64-linux-gnu -DDETACH_KERNEL_DRIVER=ON
cmake --build "$work/build" -j4
cmake --install "$work/build"
ldconfig
ldd /usr/bin/welle-cli | grep -q "$LIB/librtlsdr.so.0" || { echo "welle-cli does not use the new driver"; exit 1; }
