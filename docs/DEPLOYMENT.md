# DEPLOYMENT — COSTA-CHAMBLY

_Mise à jour : 7 décembre 2026 — Taktak._

## Ce qui est « en ligne »

Rien n'est déployé : ce dépôt est un registre documentaire. Son état LIVE est la branche `main` sur GitHub. Une PR n'est terminée qu'une fois fusionnée dans `main` avec la CI verte.

| Élément | Où | Contrôle |
|---|---|---|
| Registre | `main` de `takatakca/COSTA-CHAMBLY` | Workflow `.github/workflows/registre.yml` à chaque PR et à chaque push sur `main` |
| Pièces originales | Drive privé | Lecture seulement par les agents; aucune suppression |
| Portail BesoinAvocat | Dépôt distinct `takatakca/BESOINAVOCAT.CA` | Hors de ce dépôt; aucune donnée réelle sur sa branche publique |

## Publier une modification

1. Branche `docs/<sujet>-<date>` depuis `main`.
2. `python3 -m unittest discover -s tests -v` en local.
3. PR vers `main`, CI verte, fusion.
4. Vérifier la CI sur `main` après la fusion et consigner le résultat dans `WORKLOG.md` et dans une note Drive.

## Si une application est un jour ajoutée

Ces règles valent pour tout l'écosystème et s'appliqueraient ici :
- base de données : PostgreSQL sur Coolify seulement, MongoDB interdit;
- aucun WordPress;
- courriel transactionnel par SMTP seulement, jamais Resend;
- pour un site public : conformité à la Loi 25 (responsable de la protection des renseignements personnels : Pierre Lévesque), choix de langue FR / EN / ES toujours visible, pop-up d'inscription avec le rabais nouveau client tel qu'écrit dans les notes (jamais un montant inventé), bulle d'aide discrète en bas à droite.

Aucune de ces fonctions ne s'applique au registre actuel, qui n'a pas d'interface publique ni de visiteurs à inscrire.

— Taktak
