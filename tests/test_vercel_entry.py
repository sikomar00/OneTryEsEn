"""공개 배포 진입점(api/index.py): 프록시 뒤 IP 고르기와 Host 검사 완화를 확인한다 (외부 네트워크 호출 없음)."""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("vercel_entry", os.path.join(ROOT, "api", "index.py"))
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)


class ForwardedIpTest(unittest.TestCase):
    def test_first_forwarded_address_wins(self):
        self.assertEqual(entry.forwarded_ip({"x-forwarded-for": "203.0.113.7, 10.0.0.1"}, "10.0.0.9"), "203.0.113.7")

    def test_falls_back_to_real_ip_then_socket(self):
        self.assertEqual(entry.forwarded_ip({"x-real-ip": "198.51.100.2"}, "10.0.0.9"), "198.51.100.2")
        self.assertEqual(entry.forwarded_ip({"x-forwarded-for": " "}, "10.0.0.9"), "10.0.0.9")
        self.assertEqual(entry.forwarded_ip({}, "10.0.0.9"), "10.0.0.9")

    def test_handler_overrides_only_host_and_ip(self):
        from server.app import Handler
        self.assertTrue(issubclass(entry.handler, Handler))
        self.assertIs(entry.handler.do_POST, Handler.do_POST)
        self.assertIs(entry.handler.do_GET, Handler.do_GET)


class TimeoutEnvTest(unittest.TestCase):
    def test_timeout_env_is_bounded(self):
        from server import config
        from unittest import mock
        for raw, want in [("", 30), ("25", 25), ("abc", 30), ("2", 30), ("999", 30)]:
            with mock.patch.dict(os.environ, {"NVIDIA_TIMEOUT": raw}):
                self.assertEqual(config._timeout_from_env(), want, raw)
