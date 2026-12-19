#!/bin/bash
# Install the startup picture on the Pi: sudo bash deploy/screen/install.sh
# Undo: sudo systemctl disable --now startup-screen
#       and copy /boot/firmware/cmdline.txt.before-startup-screen back over cmdline.txt
set -euo pipefail
cd "$(dirname "$0")"
install -d /usr/local/lib/chandramukhi
install -m 644 startup_screen.py startup.rgb565.gz letters.gz /usr/local/lib/chandramukhi/
install -m 644 startup-screen.service /etc/systemd/system/

# Send the start messages to console 3 instead of the screen.
cmd=/boot/firmware/cmdline.txt
if ! grep -q 'console=tty3' $cmd; then
    cp $cmd $cmd.before-startup-screen
    sed -i '1s/console=tty1/console=tty3/; 1s/$/ quiet loglevel=3 logo.nologo vt.global_cursor_default=0/' $cmd
fi
# No rainbow square from the firmware.
grep -q '^disable_splash=1' /boot/firmware/config.txt || printf '\n[all]\ndisable_splash=1\n' >> /boot/firmware/config.txt

systemctl daemon-reload
systemctl enable startup-screen
systemctl restart startup-screen
sync
