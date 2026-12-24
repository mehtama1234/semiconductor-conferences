import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT))
import assets as A  # noqa: E402


class RemoveOldAssets(unittest.TestCase):
    def test_keeps_folders_and_kept_files(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "assets"
            (f / "iso-25d").mkdir(parents=True)
            (f / "iso-25d" / "unit1.svg").write_text("<svg/>")
            for n in ("site.css", "app.js", "icon.svg", "qr-home.svg"):
                (f / n).write_text("x")
            gone = A.remove_old_assets(f, keep=lambda n: n.startswith("qr-") or n == "icon.svg")
            self.assertEqual(gone, ["app.js", "site.css"])
            self.assertTrue((f / "iso-25d" / "unit1.svg").exists())
            self.assertEqual(sorted(p.name for p in f.iterdir()), ["icon.svg", "iso-25d", "qr-home.svg"])

    def test_missing_folder_is_made(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "site" / "assets"
            self.assertEqual(A.remove_old_assets(f), [])
            self.assertTrue(f.is_dir())


if __name__ == "__main__":
    unittest.main()
