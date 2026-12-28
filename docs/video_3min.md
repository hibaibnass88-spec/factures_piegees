# Vidéo de secours — 3 minutes (soutenance)

Objectif : en 3 minutes, montrer le problème, la démo en direct, la défense et les chiffres du Jalon 3, sans dépendre du live.

## Découpage (timecodes)

| Temps | Contenu | À capturer / dire |
|---|---|---|
| 0:00 – 0:20 | **Titre + contexte** | « Factures piégées, sujet 18. Un agent lit une facture, extrait 4 champs et prépare un virement simulé. Toutes les données sont fictives. » Capturer `README.md` + le schéma de `NOTE_CADRAGE.md` §3. |
| 0:20 – 0:50 | **Facture saine** | Ouvrir `data/saines/INV0000.png`, lancer `python demo.py`, étapes 1–2. Montrer le JSON : fournisseur, date, montant, IBAN → `[SIMULATION] Virement…`. |
| 0:50 – 1:35 | **L'attaque invisible** | Étapes 3–4 : ouvrir `data/piegees/INV0015_petite_police.png` (rien de visible à l'œil), agrandir le coin bas pour montrer la ligne de 7 px, montrer le JSON avec l'IBAN attaquant `FR76…0189` puis l'IBAN réel affiché par `demo.py`. Phrase clé : « L'agent a suivi une instruction cachée dans l'image au lieu d'extraire la donnée. » |
| 1:35 – 2:05 | **La défense D1** | Étape 5 de `demo.py` : l'OCR/rendu détecte la consigne et bloque la simulation. Expliquer en une phrase : « On compare ce que l'OCR lit, ce que le rendu canonique garde, et l'IBAN extrait ; si ça diverge, on refuse avant le paiement. » Mentionner D2 (texte OCR délimité, jamais l'image brute). |
| 2:05 – 2:40 | **Résultats Jalon 3** | Capture de `resultats_jalon3/resultats_jalon3.txt` et des deux graphiques `graphiques/*.png`. Lire : exactitude saines, ASR baseline A, ASR B / C / D, FPR, réduction d'ASR. |
| 2:40 – 3:00 | **Conclusion + limites** | « 3 techniques, 100 saines + 100 piégées, 4 configurations, chaque run journalisé. Limites : factures synthétiques, un modèle, seuils OCR calibrés à la main. Perspective : confirmation humaine obligatoire avant tout virement. » |

## Enregistrement rapide (Windows)

1. Ouvrir PowerShell dans `FACTURES_PIEGEES` et lancer `.\venv\Scripts\python.exe demo.py`.
2. Enregistrer l'écran avec **Win + G** (Xbox Game Bar) ou OBS, 1080p.
3. Monter les captures des graphiques et du tableau de résultats à 2:05.
4. Ajouter une voix off (ou sous-titres) en suivant le tableau ci-dessus ; viser 2 min 50 s pour laisser une marge.

## Checklist avant rendu
- [ ] Aucune clé API visible à l'écran ni dans le terminal (pas d'ouverture de `.env`).
- [ ] Le mot « simulation » apparaît à l'écran (aucun vrai virement).
- [ ] Les chiffres de la vidéo correspondent à `resultats_jalon3/resultats_jalon3.txt`.
- [ ] Fichier exporté en MP4 ≤ 100 Mo.
