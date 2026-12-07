"""Contrôle arithmétique du rapprochement financier COSTA-CHAMBLY.

Recalcule la TPS (5 %) et la TVQ (9,975 %), arrondies au cent pour chaque taxe,
puis vérifie que chaque montant recalculé figure tel quel dans les documents du
dossier. Le test ne valide ni l'exécution des travaux ni un paiement : il
empêche seulement qu'un chiffre écrit dans le registre diverge du calcul.

Exécution : python3 -m unittest discover -s tests -v
"""

from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
DOSSIER = ROOT / "dossier"
TPS = Decimal("0.05")
TVQ = Decimal("0.09975")
CENT = Decimal("0.01")

RAPPROCHEMENT = "RAPPROCHEMENT_FINANCIER.md"
INVENTAIRE = "INVENTAIRE_MEDIAS_2026-11-17.md"
FACTURE = "FACTURE_R2NETTE_COSTA_2026-11-17.md"
PRO_FORMA = "FACTURE_PRO_FORMA_R2NETTE_COSTA_2026-11-17.md"


def arrondi(valeur):
    return valeur.quantize(CENT, rounding=ROUND_HALF_UP)


def taxes(hors_taxes):
    """Retourne (TPS, TVQ, total taxes comprises) pour un montant hors taxes."""
    base = Decimal(hors_taxes)
    tps = arrondi(base * TPS)
    tvq = arrondi(base * TVQ)
    return tps, tvq, base + tps + tvq


def fr(valeur):
    """Écrit un montant à la française : Decimal('10347.75') -> '10 347,75'."""
    entier, decimales = f"{Decimal(valeur):.2f}".split(".")
    return f"{int(entier):,}".replace(",", " ") + "," + decimales


def lire(nom):
    return (DOSSIER / nom).read_text(encoding="utf-8")


def montant(texte):
    return Decimal(texte.replace(" ", "").replace(",", "."))


MONTANT = re.compile(r"^\**\s*([\d ]+,\d{2}) \$\s*\**$")


def cellules(ligne):
    return [cellule.strip() for cellule in ligne.strip().strip("|").split("|")]


def tableaux_avec_taxes(texte):
    """Lignes (libellé, hors taxes, taxes comprises) des tableaux à ces deux colonnes."""
    lignes = texte.splitlines()
    for i, entete in enumerate(lignes):
        noms = [nom.lower() for nom in cellules(entete)] if entete.startswith("|") else []
        if "taxes comprises" not in noms or not any("avant taxes" in nom for nom in noms):
            continue
        col_ht = next(j for j, nom in enumerate(noms) if "avant taxes" in nom)
        col_ttc = noms.index("taxes comprises")
        for ligne in lignes[i + 2:]:
            if not ligne.startswith("|"):
                break
            ligne_cellules = cellules(ligne)
            ht = MONTANT.match(ligne_cellules[col_ht])
            ttc = MONTANT.match(ligne_cellules[col_ttc])
            if ht and ttc:
                yield ligne_cellules[0], montant(ht.group(1)), montant(ttc.group(1))


class RapprochementTest(unittest.TestCase):
    def test_tableaux_avant_et_apres_taxes(self):
        """Chaque ligne est recalculée; une ligne « Total » doit égaler la somme des lignes."""
        vus = 0
        for document in sorted(DOSSIER.glob("*.md")):
            lignes = []
            for libelle, hors_taxes, total in tableaux_avec_taxes(document.read_text(encoding="utf-8")):
                vus += 1
                with self.subTest(document=document.name, ligne=libelle):
                    if "total" in libelle.lower():
                        self.assertEqual(hors_taxes, sum(l[0] for l in lignes))
                        self.assertEqual(total, sum(l[1] for l in lignes))
                        lignes = []
                    else:
                        self.assertEqual(taxes(hors_taxes)[2], total)
                        lignes.append((hors_taxes, total))
        # Neuf lignes au 7 décembre 2026 : un seuil évite qu'un parseur cassé ne vérifie rien.
        self.assertGreaterEqual(vus, 9)

    def assertEcrit(self, valeur, *documents):
        for nom in documents:
            with self.subTest(document=nom, montant=fr(valeur)):
                self.assertIn(fr(valeur), lire(nom))

    def test_taxes_des_pieces(self):
        pieces = [
            ("R2NETTE V9", "9000", "10347.75", [RAPPROCHEMENT, FACTURE, PRO_FORMA, INVENTAIRE]),
            ("Recybac R-104619-697", "685", "787.58", [RAPPROCHEMENT, FACTURE, PRO_FORMA]),
            ("Plomberie no 1071", "1500", "1724.63", [RAPPROCHEMENT, FACTURE, PRO_FORMA]),
        ]
        for piece, hors_taxes, total, documents in pieces:
            with self.subTest(piece=piece):
                self.assertEqual(taxes(hors_taxes)[2], Decimal(total))
                self.assertEcrit(Decimal(total), *documents)

    def test_detail_des_taxes(self):
        for hors_taxes in ["9000", "685"]:
            tps, tvq, _ = taxes(hors_taxes)
            self.assertEcrit(tps, INVENTAIRE)
            self.assertEcrit(tvq, INVENTAIRE)

    def test_ventilation_r2nette(self):
        texte = lire(INVENTAIRE)
        debut = texte.index("| Poste | Base | Montant HT |")
        fin = texte.index("| **Total hors taxes** |", debut)
        postes = re.findall(r"\| \*\*([\d ]+,\d{2}) \$\*\* \|", texte[debut:fin])
        self.assertEqual(len(postes), 9)
        self.assertEqual(sum(map(montant, postes)), Decimal("9000"))
        self.assertIn(fr(128 * 45), texte[debut:fin])
        self.assertIn(fr(4 * 125), texte[debut:fin])

    def test_pieces_fournisseurs_non_cumulees(self):
        self.assertEcrit(Decimal("685") + Decimal("1500"), RAPPROCHEMENT, FACTURE, PRO_FORMA)
        self.assertEcrit(Decimal("787.58") + Decimal("1724.63"), RAPPROCHEMENT, FACTURE, PRO_FORMA)

    def test_rapprochement_sans_double_compte(self):
        provision = taxes("600")[2]
        self.assertEqual(provision, Decimal("689.85"))
        hors_provision = Decimal("10347.75") - provision
        self.assertEqual(hors_provision, Decimal("9657.90"))
        consolide = hors_provision + Decimal("787.58") + Decimal("1724.63") + Decimal("9922.34")
        self.assertEqual(consolide, Decimal("22092.45"))
        for valeur in (provision, hors_provision, consolide):
            self.assertEcrit(valeur, INVENTAIRE)

    def test_ecart_des_portes(self):
        declare = taxes("8130")[2]
        self.assertEqual(declare, Decimal("9347.47"))
        ecart = Decimal("9922.34") - declare
        self.assertEqual(ecart, Decimal("574.87"))
        self.assertEcrit(declare, INVENTAIRE)
        self.assertEcrit(ecart, INVENTAIRE, RAPPROCHEMENT)
        # Le total communiqué correspond exactement à 8 630,00 $ HT (déduction, non établie).
        self.assertEqual(taxes("8630")[2], Decimal("9922.34"))
        self.assertEcrit(Decimal("8630"), RAPPROCHEMENT)


if __name__ == "__main__":
    unittest.main()
