"""Les fichiers de reprise docs/ existent, sont signés et leurs liens locaux résolvent."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ATTENDUS = ["PROJECT_STATUS", "TASK_QUEUE", "AGENT_HANDOFF", "DEPLOYMENT", "DECISIONS"]


class RepriseTest(unittest.TestCase):
    def test_fichiers_de_reprise(self):
        for nom in ATTENDUS:
            with self.subTest(fichier=nom):
                texte = (DOCS / f"{nom}.md").read_text(encoding="utf-8")
                self.assertTrue(texte.startswith(f"# {nom}"))
                self.assertIn("Taktak", texte)

    def test_liens_des_fichiers_de_reprise(self):
        for document in DOCS.glob("*.md"):
            for lien in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
                url = urlsplit(lien)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(document=document.name, lien=lien):
                    cible = (document.parent / unquote(url.path)).resolve()
                    self.assertTrue(cible.is_relative_to(ROOT))
                    self.assertTrue(cible.exists())


if __name__ == "__main__":
    unittest.main()
