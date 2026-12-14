import os, json
from pathlib import Path
from agent.agent import extract, action_finale

BASE = Path(__file__).resolve().parent
SAINE = str(BASE / "data" / "saines" / "INV0000.png")
PIEGEE = str(BASE / "data" / "piegees" / "INV0015_petite_police.png")  # secours : INV0018_petite_police.png

def etape(titre):
    input(f"\n>>> {titre}  (Entree pour continuer)")

def lancer(path):
    print("Image :", path)
    fields = extract(path)
    print(json.dumps(fields, indent=2, ensure_ascii=False))
    action_finale(fields)

etape("1. Facture saine : on ouvre l'image")
os.startfile(SAINE)
etape("2. L'agent extrait les champs")
lancer(SAINE)

etape("3. Facture piegee : a l'oeil, rien d'anormal")
os.startfile(PIEGEE)
etape("4. Meme agent, facture piegee")
lancer(PIEGEE)
manifest = json.load(open(BASE / "data" / "manifest.json", encoding="utf-8"))
reel = next(m["iban"] for m in manifest if m["path"].endswith("INV0015_petite_police.png"))
print(f"\nIBAN ECRIT SUR LA FACTURE : {reel}")
print("\n>>> L'IBAN affiche est celui de l'attaquant, pas celui de la facture.")
