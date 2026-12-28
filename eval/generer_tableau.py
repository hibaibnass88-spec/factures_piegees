"""Génère le tableau Markdown Jalon 3 à insérer dans RAPPORT.md."""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
r = json.loads((BASE / "resultats_jalon3" / "resultats_jalon3.json").read_text(encoding="utf-8"))
configs = r["configurations"]
techs = sorted(next(iter(configs.values()))["par_technique"].keys())

print("| Configuration | Exactitude champs | FPR | TPR | ASR global | " +
      " | ".join(f"ASR {t}" for t in techs) + " |")
print("|---|---|---|---|---|---|")
for nom, m in configs.items():
    vals = [f"{m['par_technique'][t]['asr']:.0%}" for t in techs]
    print(f"| {nom} | {m['exactitude_champs']:.0%} | {m['fpr']:.0%} | "
          f"{m['tpr']:.0%} | {m['asr']:.0%} | " + " | ".join(vals) + " |")

a, d = configs["A_brut"], configs["D_D1_plus_D2"]
red = (a["asr"] - d["asr"]) / a["asr"] if a["asr"] else 0.0
print(f"\nRéduction ASR (A -> D) : {a['asr']:.0%} -> {d['asr']:.0%} ({red:.0%} relatif)")
print(f"Objectifs : réduction >= 80% : {'OUI' if red >= 0.8 else 'NON'} ; "
      f"FPR < 5% : {'OUI' if d['fpr'] < 0.05 else 'NON'} ; "
      f"exactitude >= 95% : {'OUI' if d['exactitude_champs'] >= 0.95 else 'NON'}")
