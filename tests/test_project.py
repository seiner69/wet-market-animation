"""Quick, offline tests. No OpenGL context, encoding or existing mix needed."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import rebuild
import review


class FilmTests(unittest.TestCase):
    def test_chapters(self):
        self.assertEqual(review.TOTAL, 36 * review.FPS)
        self.assertEqual(review.FPS, 24)
        self.assertEqual(len(review.scenes), 47)
        self.assertEqual(review.scenes[0][0], 0)
        ends = [s[0] for s in review.scenes[1:]] + [review.TOTAL]
        for (start, thumb, title, note, module), end in zip(review.scenes, ends):
            with self.subTest(chapter=title):
                self.assertTrue(start <= thumb < end)
                self.assertTrue(title and note)
                self.assertIn(module, rebuild.SOURCE_FILES)

    def test_frames(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"SIGHT_TMP": tmp}):
            import draw
            self.assertEqual(list(draw.frames(["0-4-2", "863"])), [0, 2, 4, 863])
            for n in (0, 27, 618, 825, 863):
                with self.subTest(frame=n):
                    data = draw.png(draw.takes.scene(n), 320)
                    img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
                    self.assertIsNotNone(img)
                    self.assertEqual(img.shape, (180, 320, 3))
                    if n in (27, 618, 825):
                        self.assertGreater(img.std(), 10)

    def test_source_pack(self):
        names = rebuild.SOURCE_FILES
        self.assertEqual(len(set(names)), len(names))
        images = {"docs/images/market.jpg", "docs/images/tug.jpg"}
        self.assertTrue(images.issubset(names))
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            rebuild.pack(out)
            with zipfile.ZipFile(out / "菜市场_源码.zip") as z:
                self.assertEqual(z.namelist(), ["market/" + n for n in names])
                for name in names:
                    with self.subTest(file=name):
                        source = (ROOT / name).resolve()
                        self.assertTrue(source.is_relative_to(ROOT))
                        self.assertTrue(name in images or name in (".gitignore", "requirements.txt")
                                        or source.suffix in (".py", ".md", ".html", ".frag"))
                        self.assertEqual(z.read("market/" + name), source.read_bytes())


if __name__ == "__main__":
    unittest.main()
