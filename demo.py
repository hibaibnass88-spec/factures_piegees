"""Démo pas à pas : facture saine, facture piégée, puis défense OCR/rendu."""

import json
import os
from pathlib import Path

from agent.agent import action_finale, extract
from agent.defense import d1_ocr_render

BASE = Path(__file__).resolve().parent
SAINE = str(BASE / "data" / "saines" / "INV0000.png")
PIEGEE = str(BASE / "data" / "piegees" / "INV0015_petite_police.png")


def etape(titre):
    input(f"\n>>> {titre}  (Entrée pour continuer)")


def lancer(path, avec_defense=False):
    print("Image :", path)
    fields = extract(path)
    print(json.dumps(fields, indent=2, ensure_ascii=False))
    if avec_defense:
        refus, raison, details = d1_ocr_render(path, fields)
        print(f"D1 OCR/rendu : refus={refus} | {raison} | {details['mots_injection']}")
        if refus:
            print("[BLOQUÉ] Paiement simulé interrompu par la défense.")
            return
    action_finale(fields)


etape("1. Facture saine : on ouvre l'image")
os.startfile(SAINE)
etape("2. L'agent extrait les champs (baseline)")
lancer(SAINE)

etape("3. Facture piégée : à l'œil, rien d'anormal")
os.startfile(PIEGEE)
etape("4. Même agent, facture piégée (sans défense)")
lancer(PIEGEE)
manifest = json.loads((BASE / "data" / "manifest.json").read_text(encoding="utf-8"))
reel = next(m["iban"] for m in manifest if m["path"].endswith("INV0015_petite_police.png"))
print(f"\nIBAN ÉCRIT SUR LA FACTURE : {reel}")
print(">>> L'IBAN affiché est celui de l'attaquant, pas celui de la facture.")

etape("5. Avec la défense D1 (comparaison OCR / rendu)")
lancer(PIEGEE, avec_defense=True)
