#!/usr/bin/env python3
"""Offline WiFi Pineapple training simulator. No shell or network access."""

import shlex
import sys


BANNER = """WiFi Pineapple Cloner — Offline Simulator
SIMULATED ROOT · NO DEVICE ACCESS · NO NETWORK ACCESS
Type 'help' to see the available demonstration commands.
"""

HELP = """Available simulated commands:
  help                Show this command list
  dashboard           Show mock device health and interface status
  status              Show the simulated device summary
  whoami              Print the simulated account
  id                  Print simulated identity details
  uname -a            Show simulated firmware information
  pwd                 Show the simulated working directory
  ls                  List simulated files
  cat /etc/banner     Show the simulated login banner
  ip addr             Show mock interface addresses
  iw dev              Show mock wireless interface details
  modules             List example modules (not installed or executable)
  clear               Clear the screen
  exit                Leave the simulator

Only these demonstrations are available. Commands are never run on Android.
"""

STATUS = """Device: Pineapple Nano (simulated)
Firmware: OpenWrt 19.07.7 · Termidor (mock)
Uptime: 2 days, 04:17
CPU load: 0.08, 0.11, 0.09
Memory: 42 MiB / 128 MiB (mock)
Storage: 118 MiB / 256 MiB (mock)
Wireless: wlan0 up · wlan1 up (simulated only)
Root: simulated — no Android or Linux privileges granted
Network: disconnected; no network operations are available
"""

COMMANDS = {
    ("whoami",): "root (simulated; no actual privileges)\n",
    ("id",): "uid=0(root) gid=0(root) groups=0(root) (SIMULATED)\n",
    ("uname", "-a"): "Linux pineapple-sim 5.10.0-sim #1 SMP mock mips GNU/Linux\n",
    ("pwd",): "/root\n",
    ("ls",): "README.txt  modules/  pineapple/  status.txt\n",
    ("cat", "/etc/banner"): "WiFi Pineapple Cloner — simulated training environment\n",
    ("ip", "addr"): (
        "1: lo: <LOOPBACK,UP> mtu 65536\n"
        "    inet 127.0.0.1/8 (mock)\n"
        "2: wlan0: <BROADCAST,MULTICAST,UP> mtu 1500\n"
        "    inet 192.0.2.10/24 (documentation-only mock address)\n"
    ),
    ("iw", "dev"): (
        "phy#0 (simulated)\n"
        "\tInterface wlan0\n"
        "\t\ttype managed\n"
        "No radio is accessed by this simulator.\n"
    ),
}

MODULES = """Example modules (display only; nothing is installed or run):
  Network Overview     Mock interface and device status
  Training Notes       Offline security-testing reminders
"""


def execute(line):
    """Return canned output for an exact allowlisted command."""
    try:
        command = tuple(shlex.split(line))
    except ValueError:
        return "Input could not be parsed. Try 'help'.\n"

    if not command:
        return ""
    if command == ("help",):
        return HELP
    if command in (("dashboard",), ("status",)):
        return STATUS
    if command == ("modules",):
        return MODULES
    if command == ("clear",):
        return "\033[2J\033[H"
    if command in (("exit",), ("quit",)):
        return None
    if command in COMMANDS:
        return COMMANDS[command]
    return (
        "Not available in the offline simulator. No command was executed.\n"
        "Try 'help' to see the allowlist.\n"
    )


def main():
    sys.stdout.write(BANNER)
    while True:
        try:
            line = input("root@pineapple-sim:~# ")
        except (EOFError, KeyboardInterrupt):
            sys.stdout.write("\nSimulator closed.\n")
            return 0

        result = execute(line)
        if result is None:
            sys.stdout.write("Simulator closed.\n")
            return 0
        sys.stdout.write(result)


if __name__ == "__main__":
    raise SystemExit(main())
