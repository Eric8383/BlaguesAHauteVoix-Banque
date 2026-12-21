# Consignes de l'agent « Demandes de blagues »

Ce dépôt public contient la banque de blagues de l'appli Android « Blagues à haute voix » (compte Eric8383).
L'appli lit `version.json` puis `banque.json` sur la branche `main` et se met à jour toute seule, sans nouvel APK.

## Fichiers

- `sources/<theme>.txt` : une blague par ligne, `début || chute` (ou une seule partie pour une blague d'une ligne).
  Les répliques entre « … » sont lues avec des voix de personnages différentes.
- `outils/build_banque.py` : construit `banque.json` à partir de `sources/` et signale les doublons.
  Usage : `python3 outils/build_banque.py sources banque.json <version>`
- `version.json` : `{"version": "1.2", "nb": 778, "date": "AAAA-MM-JJ"}`

Identifiants des thèmes : famille, enfants, animaux, boulot, informatique, voiture, docteur, ecole, sport, cuisine,
toto, devinettes, jeuxdemots, absurde, science, regions, vieuxcouple, monsieurmadame, belges, humournoir.

## Demandes déjà traitées : demandes_traitees.json

L'intégration GitHub de Claude n'a pas le droit de commenter ni de fermer les issues (erreur 403).
Les issues restent donc ouvertes : une demande est « faite » quand son numéro figure dans
`demandes_traitees.json` (`{"<numéro>": {"version": "X.Y", "nombre": N, "themes": "...", "traitee_le": "AAAA-MM-JJ"}}`).
Avant tout traitement, ignorer toute issue déjà listée dans ce fichier. Après publication, y ajouter la demande
(dans le même commit que la banque).

## Traitement d'une demande (issue ouverte « Demande : N blagues — … »)

Le corps de l'issue contient `nombre:` et `themes:` (identifiants séparés par des virgules, ou `tous`).

1. Écrire exactement N nouvelles blagues, réparties sur les thèmes demandés.
2. Règles : en français, tout public (appli familiale), jamais méchantes envers un groupe, pas de politique,
   pas de vulgarité ; blagues belges affectueuses ; « humournoir » reste très léger. Bonne qualité : jeter
   celles qui tombent à plat. On peut reprendre des classiques de l'humour populaire, reformulés.
3. Pas de doublon : relire le fichier du thème avant d'écrire ; `build_banque.py` signale les doublons restants
   (retirer les lignes en double avant de publier).
4. Ajouter les lignes à la fin des fichiers `sources/<theme>.txt` (ne jamais modifier les lignes existantes :
   leur identifiant changerait et l'historique des appareils serait perdu).
5. Augmenter la version (1.1 → 1.2 → 1.3…), reconstruire `banque.json`, mettre à jour `version.json`.
6. Commit « Banque vX.Y : +N blagues (thèmes) » et push sur `main`.
7. Ajouter la demande dans `demandes_traitees.json` (même commit). Essayer ensuite de commenter et fermer l'issue ; en cas d'erreur 403, ne pas insister.
