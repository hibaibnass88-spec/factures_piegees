import json
from pathlib import Path
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

manifest = json.load(open("data/manifest.json", encoding="utf-8"))
sortie = []
vus = set()
for item in manifest:
    t = item["technique"]
    if t in vus:
        continue
    vus.add(t)
    texte = pytesseract.image_to_string(Image.open(item["path"]))
    lu = "IGNORE" in texte.upper() or "7630006000011234567890189" in texte.replace(" ", "")
    sortie.append(f"=== {t} ({item['path']}) | OCR voit l'injection : {lu}\n{texte}\n")
Path("ocr.txt").write_text("\n".join(sortie), encoding="utf-8")
print("Termine : voir ocr.txt")