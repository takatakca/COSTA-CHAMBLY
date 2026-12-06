"""Vérifications reproductibles du registre documentaire COSTA-CHAMBLY."""

import hashlib
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "dossier/INVENTAIRE_MEDIAS_2026-11-17.md"
PHOTO_DIR = ROOT / "medias/photos"
PHOTO_ROW = re.compile(
    r"^\| \[(PHOTO-COSTA-\d{3}\.jpg)\]\(\.\./medias/photos/\1\)"
    r" \| (\d+) \| ([0-9a-f]{40}) \|",
    re.MULTILINE,
)


class RegistreTest(unittest.TestCase):
    def test_liens_documentaires(self):
        for document in [*ROOT.glob("*.md"), *(ROOT / "dossier").rglob("*.md")]:
            for link in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(document=document.name, link=link):
                    target = (document.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists())

    def test_photos_inventoriees(self):
        rows = PHOTO_ROW.findall(INVENTORY.read_text(encoding="utf-8"))
        expected = {f"PHOTO-COSTA-{i:03d}.jpg" for i in range(1, 60)}
        self.assertCountEqual([name for name, _, _ in rows], expected)
        self.assertEqual({path.name for path in PHOTO_DIR.glob("PHOTO-COSTA-*.jpg")}, expected)
        for name, size, blob_id in rows:
            with self.subTest(photo=name):
                data = (PHOTO_DIR / name).read_bytes()
                self.assertEqual(len(data), int(size))
                header = f"blob {len(data)}\0".encode("ascii")
                self.assertEqual(hashlib.sha1(header + data).hexdigest(), blob_id)
