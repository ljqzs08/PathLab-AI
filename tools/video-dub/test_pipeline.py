"""Offline media regression tests; no models, network, or real user recordings needed."""

import tempfile
import unittest
from pathlib import Path

# isort: split
from runtime import CACHE

# isort: split
import av
import numpy as np

import captions
import dub
import media
import speech
import synthesis


class Pipeline(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=CACHE / "tmp")
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.rows = [
            {"start": 0.2, "end": 1.2, "text": "甲：你好。", "speaker": "A"},
            {"start": 0.9, "end": 1.9, "text": "乙：Hello!", "speaker": "B"},
        ]
        self.args = dub.options(["test.mp4", "--labels"])

    def test_script_boundaries_and_overlap(self):
        self.assertEqual(captions.validate(self.rows[::-1], 2), self.rows)
        for bad in [-1, 2.1, float("nan")]:
            with self.assertRaises(ValueError):
                captions.validate([{"start": 0.8, "end": bad, "text": "x"}], 2)
        with self.assertRaises(ValueError):
            captions.validate([], 2)

    def test_transcript_formats(self):
        captions.write(self.rows, self.folder, self.args)
        srt = captions.read_script(self.folder / "captions.srt")
        self.assertEqual(srt[0]["start"], 0.2)
        self.assertEqual(srt[1]["text"], "B：乙：Hello!")
        self.assertIn("00:00:00.900 --> 00:00:01.900", (self.folder / "captions.vtt").read_text("utf8"))
        self.assertIn("0:00:00.90,0:00:01.90", (self.folder / "captions.ass").read_text("utf8"))

    def test_pauses_and_punctuation(self):
        items = speech.split_words(
            [(" Hi.", 0.1, 0.5), (" Wow", 0.6, 1), (" there", 1.2, 1.6), ("ok", 2.4, 3)]
        )
        self.assertEqual([r["text"] for r in items], ["Hi.", "Wow there", "ok"])
        with self.assertRaisesRegex(ValueError, "静音"):
            speech.recognize(np.zeros(16000), self.args)

    def test_style_and_silence(self):
        self.assertTrue(synthesis.instruction("温柔").isascii())
        with self.assertRaises(ValueError):
            synthesis.instruction("不要念出这句说明")
        with self.assertRaises(ValueError):
            media.fit(np.zeros(8000), 24000, 1)

    def test_tempo(self):
        x = np.sin(np.arange(48000) * np.pi / 20).astype("float32")
        for length in [12000, 36000, 72000]:
            y, _ = media.fit(x, length, 1.0)
            self.assertLessEqual(len(y), length)
            self.assertGreater(len(y), length * 0.7)
            self.assertEqual((y[0], y[-1]), (0.0, 0.0))

    def test_requested_speed(self):
        x = np.sin(np.arange(24000) * np.pi / 20).astype("float32")
        slower, _ = media.fit(x, 36000, 0.85)
        faster, _ = media.fit(x, 36000, 1.25)
        self.assertGreater(len(slower), len(faster) * 1.3)

    def test_video_clock(self):
        path = self.folder / "offset.mp4"
        media.ff(
            "-f",
            "lavfi",
            "-i",
            "color=s=320x180:d=2:r=25",
            "-itsoffset",
            "0.5",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=600:d=1",
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            path,
        )
        audio = media.extract(path, media.probe(path), False)
        self.assertLess(np.abs(audio[:7200]).max(), 0.002)
        self.assertGreater(np.abs(audio[9600:17600]).max(), 0.02)

    def test_mux(self):
        path = self.folder / "input with spaces.mp4"
        media.ff(
            "-f",
            "lavfi",
            "-i",
            "color=s=640x360:d=2:r=25",
            "-f",
            "lavfi",
            "-i",
            "sine=d=2",
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            path,
        )
        for sub, fmt in [("soft", "mp4"), ("soft", "mkv"), ("burn", "mp4"), ("external", "mkv")]:
            with self.subTest(sub=sub, fmt=fmt):
                self.args.sub = sub
                self.args.format = fmt
                self.args.mix = "overlay"
                work = self.folder / (sub + fmt)
                work.mkdir()
                captions.write(self.rows, work, self.args)
                synthesis.save_wav(work / "dub.wav", np.sin(np.arange(48000) * 0.1) * 0.15)
                out = media.mux(path, media.probe(path), work, self.args)
                with av.open(str(out)) as v:
                    self.assertEqual(len(v.streams.subtitles), int(sub == "soft"))
                    self.assertEqual(sum(1 for _ in v.decode(video=0)), 50)
                media.ff("-i", out, "-map", "0:a", "-map", "0:v", "-f", "null", "-")

    def test_safe_output(self):
        self.assertTrue((CACHE / "tmp").is_dir())
        path = self.folder / "noaudio.mp4"
        media.ff("-f", "lavfi", "-i", "color=s=320x180:d=1", "-c:v", "libx264", path)
        with self.assertRaisesRegex(ValueError, "输出目录"):
            dub.main([str(path), "--out", str(self.folder)])
        with self.assertRaisesRegex(ValueError, "没有音轨"):
            dub.main([str(path)])


if __name__ == "__main__":
    unittest.main()
