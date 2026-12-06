# Analyse d'un concurrent direct — Encircle

**Date de vérification :** 6 décembre 2026
**Produit étudié :** Encircle, documentation terrain pour entreprises de restauration après sinistre.
**Portée :** comparaison fonctionnelle avec le dossier documentaire COSTA-CHAMBLY. Encircle est un produit logiciel commercial; COSTA-CHAMBLY est un dossier de réclamation, pas un SaaS concurrent. La comparaison sert à relever les fonctions de preuve et de traçabilité qui renforceraient notre méthode documentaire. Aucun abonnement ni essai Encircle n'a été souscrit.

## Capacités vérifiées chez Encircle

D'après les pages produit et d'aide officielles consultées :

1. Photos, vidéos et images 360° organisées automatiquement par pièce/zone; notes et données de chantier réunies dans un même dossier.
2. Capture hors ligne avec synchronisation lorsque la connexion revient.
3. Relevés d'humidité et données de séchage documentés sur le terrain.
4. Plans 2D et mesures de pièces à partir d'un balayage mobile.
5. Inventaire de biens, emballage et rapports de pertes de contenu.
6. Événements et jalons de dossier, avec date/heure, historique de modification et inclusion possible dans les rapports.
7. IA de résumé vidéo et génération d'un périmètre de travaux structuré, annoncé comme aligné sur les normes IICRC.
8. Rapports PDF et intégration Xactimate; API publique pour connecter les données de dossier à d'autres systèmes.

Sources officielles :
- [Encircle — plateforme](https://www.getencircle.com/)
- [Encircle — documentation terrain](https://www.getencircle.com/solutions/field-documentation/)
- [Encircle — événements et jalons](https://help.encircleapp.com/hc/en-us/articles/41332642778893-Events-Milestones)
- [Encircle — Scope](https://help.encircleapp.com/hc/en-us/articles/44380323787789-What-is-Encircle-Scope)
- [Encircle — intégrations](https://www.getencircle.com/solutions/integrations/)
- [Encircle — API](https://www.getencircle.com/home/api/)

## Écart constaté avec COSTA-CHAMBLY

| Capacité | État dans notre dossier | Amélioration recommandée |
|---|---|---|
| Médias et index | 59 photos et 17 vidéos inventoriées; liens et correspondances déjà contrôlés | Ajouter une fiche de métadonnées par média : zone/pièce, orientation, date fiable, appareil/source, sujet visible, hash |
| Classement spatial | Lots et identifiants de fichiers présents; classement par pièce non confirmé pour chaque média | Ajouter un plan simple du local et des identifiants de zones; ne pas inventer les dimensions |
| Chronologie | Chronologie de pièces et dates documentées | Journal événementiel daté : constat, visite, autorisation, début/fin travaux, facture, réponse assureur; conserver date source et date de saisie distinctes |
| Intégrité et garde | Inventaire SHA-256 annoncé dans les archives V10 | Modèle de registre de chaîne de possession ajouté dans REGISTRE_CHAINE_DE_GARDE.md; consigner les opérations futures sans reconstituer des événements non prouvés |
| Données techniques | Photos, vidéos, facture de plomberie; pas de relevés instrumentaux documentés dans les sources consultées | Ajouter uniquement les relevés réels d'un technicien qualifié (humidité, température, équipement, calibration, lieu, heure) |
| Inventaire des biens | 27 lignes/groupes rapportés dans les listes photographiées | Matrice unitaire : description, marque/modèle/série, propriétaire, fixe/mobile, preuve d'achat, état, valeur et référence photo |
| Rapport de contestation | Lettre et contestation motivée existent dans Drive | Matrice livrée dans MATRICE_CONTESTATION_EXPERT.md; elle relie chaque affirmation adverse à la pièce, à la lacune, à la demande de clarification et à son statut |
| Partage | Pièces privées Drive; présence du profil client BesoinAvocat non vérifiée | Journaliser tout export et tout partage; limiter les accès aux destinataires autorisés et vérifier le reçu de dépôt |

## Améliorations utiles à intégrer immédiatement à notre méthode

- Matrice de contestation : livrée dans dossier/MATRICE_CONTESTATION_EXPERT.md; huit sujets litigieux reliés aux preuves présentes et aux lacunes.
- Registre de garde : modèle vierge livré dans dossier/REGISTRE_CHAINE_DE_GARDE.md; il ne prétend pas consigner les opérations passées.
- Index par zone : attribuer un code aux pièces et zones uniquement après confirmation d'un plan ou d'une visite; rattacher les médias aux zones après inspection.
- Journal d'événements : enregistrer les dates exactes des événements et leur source, en distinguant date capturée, date déclarée et date vérifiée.
- Rapport de synthèse : conserver un seul rapport principal avec annexes versionnées; chaque chiffre renvoie à une pièce source.
- Mode hors ligne : pertinent uniquement si une future application de capture terrain est construite. Il ne justifie pas d'ajouter un service payant au dossier actuel.

## Limites et décision

Encircle annonce des fonctions conçues pour les entreprises de restauration après sinistre. Certaines sont des fonctionnalités payantes ou liées à des équipements et intégrations externes. Nous n'avons pas accès à un compte client Encircle; les capacités ci-dessus sont celles annoncées dans les pages officielles, pas une validation par compte client ou essai.

Pour COSTA-CHAMBLY, les meilleures améliorations immédiates sont des contrôles documentaires sans abonnement : index spatial, chronologie d'événements, registre de garde et matrice de contestation. Ne pas ajouter un plugin tiers ou un abonnement pour un dossier unique sans ordre distinct.

— Taktak
