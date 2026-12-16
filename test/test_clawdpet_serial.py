"""Serial binding and handshake regressions. No hardware access."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import clawdpet_daemon as daemon
import clawdpet_port as ports


class SerialConnectionTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.binding = Path(temp.name) / "serial"
        self.binding.write_text("AA:BB\n", encoding="utf-8")
        self.other = SimpleNamespace(device="COM4", vid=0x303A, serial_number="CE:01")
        self.pet = SimpleNamespace(device="COM9", vid=0x303A, serial_number="aa:bb")
        self.devices = [self.other, self.pet]
        for obj, name, value in [
            (ports, "BINDING", self.binding),
            (ports.list_ports, "comports", Mock(return_value=self.devices)),
            (daemon.serial, "Serial", Mock()),
            (daemon, "time", Mock()),
        ]:
            patcher = patch.object(obj, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.daemon = daemon.Daemon.__new__(daemon.Daemon)
        self.daemon.explicit_port = None
        self.daemon.log = Mock()
        self.ser = daemon.serial.Serial.return_value
        daemon.time.monotonic.side_effect = [0, 0.1, 0.2, 2]

    def test_only_other_board_never_opens(self):
        self.devices.remove(self.pet)
        self.assertEqual(self.daemon._open_serial(), (None, None))
        daemon.serial.Serial.assert_not_called()
        with self.assertRaises(SystemExit):
            ports.require_port()

    def test_explicit_port_cannot_fall_back_or_override_binding(self):
        for port in ("COM3", "COM4"):
            self.daemon.explicit_port = port
            self.assertEqual(self.daemon._open_serial(), (None, None))
        daemon.serial.Serial.assert_not_called()

    def test_missing_or_empty_binding_disables_auto_discovery(self):
        self.binding.unlink()
        self.assertIsNone(ports.find_port())
        self.assertEqual(ports.find_port("COM9"), "COM9")
        self.binding.touch()
        self.assertIsNone(ports.find_port())

    def test_missing_or_ambiguous_serial_is_rejected(self):
        self.other.serial_number = self.pet.serial_number
        self.assertIsNone(ports.find_port())
        self.other.serial_number = None
        self.pet.vid = 0x1234
        self.assertIsNone(ports.find_port())

    def test_reconnect_follows_bound_board_to_new_port(self):
        self.assertEqual(ports.require_port(), "COM9")
        self.pet.device = "COM12"
        self.ser.readline.side_effect = [b"[recv] 'ping'\n", b"pong\r\n"]
        self.assertEqual(self.daemon._open_serial(), (self.ser, "COM12"))
        self.assertEqual(daemon.serial.Serial.call_args.args[0], "COM12")
        self.ser.write.assert_called_once_with(b"ping\n")
        self.ser.close.assert_not_called()

    def test_firmware_boot_banner_is_accepted(self):
        self.ser.readline.return_value = b"[ClawdPet] boot ok (Multi-Agent Cyber HUD v3)\r\n"
        self.assertEqual(self.daemon._open_serial(), (self.ser, "COM9"))
        self.ser.close.assert_not_called()

    def test_noise_and_timeout_release_handle(self):
        self.ser.readline.side_effect = [b"boot ok\n", b"not pong\n"]
        self.assertEqual(self.daemon._open_serial(), (None, None))
        self.ser.close.assert_called_once_with()

    def test_ping_timeout_releases_handle(self):
        self.ser.write.side_effect = daemon.serial.SerialTimeoutException()
        self.assertEqual(self.daemon._open_serial(), (None, None))
        self.ser.close.assert_called_once_with()

    def test_unplug_during_handshake_releases_handle(self):
        self.ser.readline.side_effect = OSError("unplugged")
        self.assertEqual(self.daemon._open_serial(), (None, None))
        self.ser.close.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
