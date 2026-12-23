"""VisionX camera performance and diagnostic tests."""

import unittest

from app.vision.fps_monitor import FPSMonitor


class TestFPSMonitor(unittest.TestCase):
    def test_initial_fps_is_zero(self):
        monitor = FPSMonitor()
        self.assertEqual(monitor.fps, 0.0)

    def test_update_returns_float(self):
        monitor = FPSMonitor()
        value = monitor.update()
        self.assertIsInstance(value, float)

    def test_reset_clears_fps_and_timer(self):
        monitor = FPSMonitor()
        monitor.update()
        monitor.fps = 25.0
        monitor.reset()
        self.assertEqual(monitor.fps, 0.0)
        self.assertEqual(monitor._last_time, 0.0)

    def test_invalid_smoothing_raises_error(self):
        with self.assertRaises(ValueError):
            FPSMonitor(smoothing=1.0)


if __name__ == "__main__":
    unittest.main()
