"""Resolve the local ClawdPet USB binding without opening any serial port."""
from pathlib import Path
import sys

from serial.tools import list_ports

BINDING = Path.home() / ".clawdpet_serial"


def find_port(explicit=None):
    try:
        wanted = BINDING.read_text(encoding="utf-8-sig").strip().casefold()
    except FileNotFoundError:
        # A user may explicitly select a port before setting up automatic discovery.
        return explicit or None
    except (OSError, UnicodeError):
        return None
    if not wanted:
        return None

    matches = [p.device for p in list_ports.comports()
               if p.vid == 0x303A and (p.serial_number or "").casefold() == wanted
               and (not explicit or p.device == explicit)]
    return matches[0] if len(matches) == 1 else None


def require_port(explicit=None):
    port = find_port(explicit)
    if not port:
        sys.exit(f"No matching ClawdPet device. Check {BINDING} and the USB connection.")
    return port


if __name__ == "__main__":
    # Git Bash consumes this directly as --upload-port, without a trailing CR.
    sys.stdout.write(require_port(sys.argv[1] if len(sys.argv) > 1 else None))
