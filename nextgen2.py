#!/usr/bin/env python3
"""NextGen.2 (alpha): look for nearby systems. It only discovers; it never pairs or connects.

Usage:  python3 nextgen2.py [--bluetooth] [--wireless]
Both scans are off unless you ask for them.
Needs: bluez (Bluetooth), avahi-utils (systems that announce themselves on your network).
"""
import argparse
import subprocess


def run(*cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=30)
    except FileNotFoundError:
        return f"Not available: {cmd[0]} is not installed."
    except subprocess.TimeoutExpired:
        return "The scan took too long and was stopped."
    return (p.stdout or p.stderr).strip() or "Nothing found."


def bluetooth():
    scan = run("bluetoothctl", "--timeout", "10", "scan", "on")
    if scan.startswith(("Not available", "The scan")):
        return scan
    return run("bluetoothctl", "devices")


def network():
    # Covers the local network, over Wi-Fi or cable.
    return run("avahi-browse", "--all", "--terminate", "--resolve")


def main():
    parser = argparse.ArgumentParser(description="NextGen.2 system-to-system scan (alpha)")
    parser.add_argument("--bluetooth", action="store_true", help="scan for Bluetooth devices")
    parser.add_argument("--wireless", action="store_true", help="find systems on the local network")
    args = parser.parse_args()
    if not (args.bluetooth or args.wireless):
        print("Both scans are off. Add --bluetooth and/or --wireless.")
        return
    if args.bluetooth:
        print("== Bluetooth ==\n" + bluetooth())
    if args.wireless:
        print("== Wireless / local network ==\n" + network())


if __name__ == "__main__":
    main()
