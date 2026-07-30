import unittest

import numpy as np

from app import AudioMonitorApp


class AudioCallbackTests(unittest.TestCase):
    def setUp(self):
        self.app = AudioMonitorApp.__new__(AudioMonitorApp)
        self.input_data = np.array([[-1.0], [-0.5], [0.5], [1.0]], dtype=np.float32)
        self.output_data = np.empty_like(self.input_data)

    def run_callback(self, volume):
        self.app.output_volume = volume
        self.app.audio_callback(
            self.input_data,
            self.output_data,
            len(self.input_data),
            None,
            None,
        )

    def test_mute(self):
        self.run_callback(0.0)
        np.testing.assert_array_equal(self.output_data, np.zeros_like(self.input_data))

    def test_half_volume(self):
        self.run_callback(0.5)
        np.testing.assert_allclose(self.output_data, self.input_data * 0.5)

    def test_full_volume(self):
        self.run_callback(1.0)
        np.testing.assert_array_equal(self.output_data, self.input_data)


class OutputVolumeTests(unittest.TestCase):
    def test_slider_updates_volume_and_label(self):
        app = AudioMonitorApp.__new__(AudioMonitorApp)
        app.volume_label = type("Label", (), {"title": ""})()
        slider = type("Slider", (), {"value": 42.4})()

        app.set_output_volume(slider)

        self.assertEqual(app.output_volume, 0.42)
        self.assertEqual(slider.value, 42)
        self.assertEqual(app.volume_label.title, "Output Volume: 42%")


if __name__ == "__main__":
    unittest.main()
