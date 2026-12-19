#!/usr/bin/env bash
# Prepares a freshly written Raspberry Pi OS Lite (Trixie) card for Chandramukhi:
#   1. writes the first-boot settings (user, SSH key, Wi-Fi) to the boot partition
#   2. grows the system partition to 24 GiB and adds a data partition, mounted at /data
#
# Run on the laptop:  sudo deploy/prepare-card.sh /dev/sdX
# Passwords are asked for here and stored only on the card, as hashes.
set -euo pipefail

PI_HOSTNAME=chandramukhi
DATA_LABEL=chandra-data
DATA_START=$((24 * 1024 * 2048))   # 24 GiB, in 512-byte sectors

die() { echo "STOP: $*" >&2; exit 1; }

check_card() {
  local dev=$1
  [[ -b $dev ]] || die "$dev is not a drive"
  [[ $(lsblk -dno TYPE "$dev") == disk ]] || die "$dev is not a whole drive"
  [[ $(lsblk -dno TRAN "$dev" | xargs) == usb && $(lsblk -dno RM "$dev" | xargs) == 1 ]] \
    || die "$dev is not a removable USB card"
  local bytes; bytes=$(lsblk -bdno SIZE "$dev")
  (( bytes > 50000000000 && bytes < 140000000000 )) || die "$dev is not a 64-128 GB card"
  [[ $(lsblk -no LABEL "${dev}1") == bootfs && $(lsblk -no LABEL "${dev}2") == rootfs ]] \
    || die "$dev does not hold Raspberry Pi OS"
}

release_card() {
  local dev=$1 part
  udevadm settle
  for part in "$dev"?; do
    while findmnt -rno TARGET "$part" >/dev/null; do umount "$part"; done
  done
}

split_card() {   # works on a drive or an image file
  # sfdisk, not parted: parted changes the disk ID, and the Pi finds its system by that ID.
  local id root_start
  id=$(sfdisk --disk-id "$1")
  root_start=$(sfdisk -d "$1" | sed -nE '/^[^ ]+2 :/s/.*start= *([0-9]+).*/\1/p')
  [[ -n $root_start ]] || die "cannot read the partition table"
  echo "$root_start, $((DATA_START - root_start))" | sfdisk -q --no-reread -N 2 "$1"
  echo "$DATA_START, +, L" | sfdisk -q --no-reread --append "$1"
  [[ $(sfdisk --disk-id "$1") == "$id" ]] || die "the disk ID changed, the Pi would not start"
}

# Reads PI_USER, PI_PASSWORD, WIFI_SSID, WIFI_PASSWORD, SSH_KEY, TIMEZONE, KEYBOARD
write_settings() {
  local boot=$1
  PI_HASH=$(printf '%s' "$PI_PASSWORD" | openssl passwd -6 -stdin) \
  PI_HOSTNAME=$PI_HOSTNAME PI_USER=$PI_USER WIFI_SSID=$WIFI_SSID \
  WIFI_PASSWORD=$WIFI_PASSWORD SSH_KEY=$SSH_KEY TIMEZONE=$TIMEZONE KEYBOARD=$KEYBOARD \
  python3 -I - "$boot" <<'PY'
import hashlib, json, os, pathlib, sys
env, boot = os.environ, pathlib.Path(sys.argv[1])
user = {
    "name": env["PI_USER"],
    "groups": "adm,dialout,cdrom,audio,users,sudo,video,games,plugdev,input,gpio,spi,i2c,netdev,render",
    "shell": "/bin/bash",
    "lock_passwd": False,
    "passwd": env["PI_HASH"],
    "sudo": "ALL=(ALL) NOPASSWD:ALL",   # Raspberry Pi OS's own default
    "ssh_authorized_keys": [env["SSH_KEY"]],
}
config = {
    "hostname": env["PI_HOSTNAME"],
    "manage_etc_hosts": True,
    "timezone": env["TIMEZONE"],
    "keyboard": {"model": "pc105", "layout": env["KEYBOARD"]},
    "users": [user],
    "enable_ssh": True,
    "ssh_pwauth": False,
    "growpart": {"mode": "off"},
    "resize_rootfs": False,
    "runcmd": [
        ["chown", f"{env['PI_USER']}:{env['PI_USER']}", "/data"],
        ["sed", "-i", "s/^# *en_US.UTF-8 UTF-8/en_US.UTF-8 UTF-8/", "/etc/locale.gen"],
        ["locale-gen"],
        ["update-locale", "LANG=en_US.UTF-8"],
        ["raspi-config", "nonint", "do_boot_behaviour", "B2"],   # log in by itself on its own screen
    ],
}
# JSON is valid YAML, and quotes every special character safely.
(boot / "user-data").write_text("#cloud-config\n" + json.dumps(config, indent=2) + "\n")

network = {"version": 2, "ethernets": {"eth0": {"dhcp4": True, "optional": True}}}
if env["WIFI_SSID"]:
    psk = hashlib.pbkdf2_hmac("sha1", env["WIFI_PASSWORD"].encode(), env["WIFI_SSID"].encode(), 4096, 32).hex()
    network["wifis"] = {"wlan0": {
        "dhcp4": True, "optional": True, "regulatory-domain": "CH",
        "access-points": {env["WIFI_SSID"]: {"password": psk}}}}
(boot / "network-config").write_text(json.dumps({"network": network}, indent=2) + "\n")
PY
}

ask_settings() {
  local again
  read -rp "User name on the Pi [$SUDO_USER]: " PI_USER; PI_USER=${PI_USER:-$SUDO_USER}
  [[ $PI_USER =~ ^[a-z][a-z0-9_-]*$ ]] || die "use small letters and digits for the user name"
  while :; do
    read -rsp "New password for the Pi: " PI_PASSWORD; echo
    read -rsp "Same password again: " again; echo
    [[ -n $PI_PASSWORD && $PI_PASSWORD == "$again" ]] && break
    echo "They do not match, try again."
  done
  read -rp "Wi-Fi name (empty = network cable only): " WIFI_SSID
  WIFI_PASSWORD=
  if [[ -n $WIFI_SSID ]]; then
    while :; do
      read -rsp "Wi-Fi password: " WIFI_PASSWORD; echo
      (( ${#WIFI_PASSWORD} >= 8 && ${#WIFI_PASSWORD} <= 63 )) && break
      echo "A Wi-Fi password has 8 to 63 characters, try again."
    done
  fi
}

main() {
  [[ $EUID == 0 && -n ${SUDO_USER:-} ]] || die "run it with sudo"
  local dev=${1:?give the card, for example /dev/sdf} mnt answer key_file
  check_card "$dev"
  key_file=$(getent passwd "$SUDO_USER" | cut -d: -f6)/.ssh/id_rsa.pub
  SSH_KEY=$(<"$key_file")
  TIMEZONE=Europe/Zurich
  KEYBOARD=$(. /etc/default/keyboard; echo "${XKBLAYOUT%%,*}")

  lsblk -o NAME,SIZE,LABEL,MODEL "$dev"
  read -rp "Prepare this card? Type yes: " answer
  [[ $answer == yes ]] || die "nothing was changed"
  ask_settings

  release_card "$dev"
  if [[ ! -b ${dev}3 ]]; then
    split_card "$dev"
    partprobe "$dev"
    release_card "$dev"
    [[ -b ${dev}3 ]] || die "the new partition did not appear; take the card out, put it back, and tell Claude"
    e2fsck -fy "${dev}2" || (( $? == 1 ))   # 1 means "fixed", which is fine
    resize2fs "${dev}2"
    mkfs.ext4 -q -F -L "$DATA_LABEL" "${dev}3"
  elif [[ $(blkid -o value -s LABEL "${dev}3") != "$DATA_LABEL" ]]; then
    die "${dev}3 exists but is not the data partition"
  fi

  release_card "$dev"
  mnt=$(mktemp -d)
  trap 'umount "'"$mnt"'" 2>/dev/null || true; rmdir "'"$mnt"'" 2>/dev/null || true' EXIT
  mount "${dev}2" "$mnt"
  mkdir -p "$mnt/data"
  grep -q "LABEL=$DATA_LABEL" "$mnt/etc/fstab" \
    || echo "LABEL=$DATA_LABEL  /data  ext4  defaults,noatime,nofail  0  2" >> "$mnt/etc/fstab"
  umount "$mnt"
  mount "${dev}1" "$mnt"
  write_settings "$mnt"
  sed -i 's/ resize\b//' "$mnt/cmdline.txt"   # the system must not grow over the data
  umount "$mnt"
  sync
  release_card "$dev"
  echo; lsblk -o NAME,SIZE,FSTYPE,LABEL "$dev"
  echo "Done. Take the card out and put it in the Pi."
}

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then main "$@"; fi
