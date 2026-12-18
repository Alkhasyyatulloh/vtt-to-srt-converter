import unittest
from vtt_to_srt_converter import vtt_to_srt
class T(unittest.TestCase):
    def test_convert(self):
        vtt = "WEBVTT\n\nNOTE skip me\n\n1\n00:00:01.000 --> 00:00:03.500 align:start\n<b>Hello</b> world\n\n00:04.000 --> 00:05.000\nSecond\n"
        out = vtt_to_srt(vtt)
        self.assertIn("1\n00:00:01,000 --> 00:00:03,500\nHello world", out)
        self.assertIn("2\n00:00:04,000 --> 00:00:05,000\nSecond", out)
        self.assertNotIn("NOTE", out)
if __name__ == "__main__": unittest.main()
