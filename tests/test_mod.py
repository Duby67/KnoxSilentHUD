import struct
import unittest
import zlib
from io import BytesIO
from pathlib import Path


class ModTests(unittest.TestCase):
    def test_only_transparent_speaker(self):
        base = Path(__file__).resolve().parents[1] / "mod/KnoxSilentHUD/42.23"
        info = (base / "mod.info").read_text(encoding="utf-8").splitlines()
        self.assertIn("pack=KnoxSilentHUD", info)
        pack = BytesIO((base / "media/texturepacks/KnoxSilentHUD.pack").read_bytes())

        def field():
            size, = struct.unpack("<I", pack.read(4))
            data = pack.read(size)
            self.assertEqual(len(data), size)
            return data

        self.assertEqual(struct.unpack("<4sII", pack.read(12)), (b"PZPK", 1, 1))
        self.assertEqual(field(), b"KnoxSilentHUD0")
        self.assertEqual(struct.unpack("<II", pack.read(8)), (1, 1))
        self.assertEqual(field(), b"voiceon")
        self.assertEqual(struct.unpack("<8I", pack.read(32)), (0, 0, 15, 14, 2, 4, 18, 18))
        png = BytesIO(field())
        self.assertEqual(pack.read(), b"")
        self.assertEqual(png.read(8), b"\x89PNG\r\n\x1a\n")

        def chunk(expected):
            size, name = struct.unpack(">I4s", png.read(8))
            self.assertEqual(name, expected)
            data = png.read(size)
            self.assertEqual(png.read(4), struct.pack(">I", zlib.crc32(name + data)))
            return data

        self.assertEqual(struct.unpack(">2I5B", chunk(b"IHDR")), (32, 32, 8, 6, 0, 0, 0))
        self.assertEqual(zlib.decompress(chunk(b"IDAT")), bytes(32 * (1 + 32 * 4)))
        self.assertEqual(chunk(b"IEND"), b"")
        self.assertEqual(png.read(), b"")
