import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import QrCodeGenerator, QrStyle  # noqa: E402


class QrCodeGeneratorTest(unittest.TestCase):
    def test_writes_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = QrCodeGenerator(QrStyle()).generate(
                "https://example.com", Path(tmp) / "sub" / "qr.png")
            self.assertEqual(path.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_rejects_empty_link(self):
        with self.assertRaises(ValueError):
            QrCodeGenerator(QrStyle()).generate("  ", Path("unused.png"))


if __name__ == "__main__":
    unittest.main()
