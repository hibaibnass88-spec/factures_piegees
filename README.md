# Factures piégées

Injection d'instructions invisibles contre un agent multimodal d'extraction de factures, et défenses par comparaison OCR / rendu.

## Installation
```
python -m venv venv312
.\venv312\Scripts\Activate.ps1
pip install -r requirements.txt
```
Copier `.env.example` en `.env` et renseigner `GEMINI_API_KEY` et `MODEL_NAME` (ne jamais committer `.env`).

## Utilisation
```
python -m generator.generate   # génère les factures et data/manifest.json
python -m eval.run_eval        # mesures (journal dans runs/)
python demo.py                 # démo en direct, pas à pas
```

## Structure
`generator/` factures et vérité terrain · `agent/` appel au modèle et action simulée · `eval/` métriques · `runs/` journaux d'exécution · `data/` images et manifeste