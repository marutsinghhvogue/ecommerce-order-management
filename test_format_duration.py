import unittest

from format_duration import format_duration


class FormatDurationTest(unittest.TestCase):
    def test_hours_minutes_seconds(self):
        self.assertEqual(format_duration(3661), "1h 1m 1s")

    def test_zero(self):
        self.assertEqual(format_duration(0), "0s")

    def test_seconds_only(self):
        self.assertEqual(format_duration(59), "59s")

    def test_zero_units_left_out(self):
        self.assertEqual(format_duration(60), "1m")
        self.assertEqual(format_duration(3600), "1h")
        self.assertEqual(format_duration(3601), "1h 1s")

    def test_large_hours(self):
        self.assertEqual(format_duration(90061), "25h 1m 1s")

    def test_float_truncated(self):
        self.assertEqual(format_duration(61.9), "1m 1s")

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

    def test_non_finite_raises(self):
        with self.assertRaises(ValueError):
            format_duration(float("nan"))
        with self.assertRaises(ValueError):
            format_duration(float("inf"))

    def test_bad_type_raises(self):
        with self.assertRaises(TypeError):
            format_duration("10")
        with self.assertRaises(TypeError):
            format_duration(True)


if __name__ == "__main__":
    unittest.main()
