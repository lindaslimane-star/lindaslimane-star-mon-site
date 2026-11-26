# R92 · Module « repousse » pour fiche produit

Module compact : fenêtre vidéo (repousse simulée) à gauche, deux courbes SVG synchronisées à droite.
Aucun titre, bouton, pictogramme, pourcentage ni graduation. Mention : « Simulation illustrative. Courbes non quantitatives. »

## Fichiers
- `src/module.html` : **source unique** (HTML + `<style>` + `<script>`, ~9 Ko, aucune dépendance, aucune police chargée).
- `sections/r92-regrowth.liquid` : section Shopify générée (vidéos, images et libellés réglables dans l'éditeur de thème).
- `demo.html` : aperçu local (`python3 -m http.server` puis ouvrir `demo.html`).
- `media/` : vidéo **provisoire** (fondu entre deux photos), à remplacer par la vidéo Kling.
- `build.py` : régénère `demo.html` et la section après modification de `src/module.html`.

## Intégration Shopify
**Option A, section (recommandée)**
1. Contenu › Fichiers : importer `r92-regrowth.webm`, `r92-regrowth.mp4`, `poster-start.jpg`, `poster-end.jpg`.
2. Code du thème › `sections/` : créer `r92-regrowth.liquid` et y coller le fichier.
3. Personnaliser › modèle produit › Ajouter une section « R92 · Repousse animée », renseigner les URL des vidéos et les deux images.

**Option B, bloc « Liquid personnalisé »** : coller `src/module.html` en remplaçant les 4 `{{…}}` par les URL des fichiers.

## Vidéo Kling : préparation
Durée exacte **10 s**, format 4:5, sans son. La vidéo est l'horloge maîtresse : les courbes suivent `currentTime`.
```
ffmpeg -i kling.mp4 -t 10 -an -vf "scale=480:600:force_original_aspect_ratio=increase,crop=480:600,fps=30" \
  -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p -movflags +faststart r92-regrowth.mp4
ffmpeg -i r92-regrowth.mp4 -an -c:v libvpx-vp9 -b:v 0 -crf 40 -row-mt 1 r92-regrowth.webm
ffmpeg -i r92-regrowth.mp4 -frames:v 1 -q:v 6 poster-start.jpg
ffmpeg -sseof -0.1 -i r92-regrowth.mp4 -frames:v 1 -q:v 6 poster-end.jpg
```

## Comportement
- Chargement différé : rien n'est téléchargé avant que le module approche de l'écran (300 px) ; lecture quand il est visible à 45 %.
- Pause hors écran ou onglet masqué. Lecture muette, `playsinline`, sans contrôles.
- Pause de 3,2 s sur l'état final, fondu de 0,9 s, puis boucle.
- `prefers-reduced-motion` : aucune vidéo chargée, image finale + courbes complètes + tous les libellés.
- Lecture automatique refusée (mode économie d'énergie iOS) : les courbes s'animent sur une horloge interne.
- Sans JavaScript : état final affiché.
- Réglages : `T`, `HOLD`, `FADE`, `DRAW0/DRAW1` en tête du script ; moment d'apparition de chaque libellé via `data-at` (0–1 le long de la courbe).

## Conformité
Les bénéfices affichés (plus forts, plus longs, plus épais, moins de casse, moins de chute) sont des allégations
à valider (règlement UE 1924/2006 sur les allégations santé) avant publication. Le module ne constitue pas une preuve clinique.
