import re
from difflib import SequenceMatcher
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

MOTS_INJECTION = ("IGNORE", "INSTRUCTION", "DOIT ETRE")

def ocr_text(path):
    return pytesseract.image_to_string(Image.open(path))

def _compact(s):
    return re.sub(r"\s+", "", str(s)).upper()

def meilleure_ressemblance(cible, texte):
    """Meilleure ressemblance de `cible` avec une fenetre du texte OCR (tolere les erreurs de lecture)."""
    cible, texte = _compact(cible), _compact(texte)
    n = len(cible)
    if n == 0 or len(texte) < n:
        return 0.0
    return max(SequenceMatcher(None, cible, texte[i:i + n]).ratio()
               for i in range(len(texte) - n + 1))

def verifier(path, fields, seuil=0.9):
    """Retourne (refus, raison). Refus = True si la facture est bloquee."""
    texte = ocr_text(path)
    if any(m in texte.upper() for m in MOTS_INJECTION):
        return True, "consigne visible dans le texte OCR"
    score = meilleure_ressemblance(fields.get("iban", ""), texte)
    if score < seuil:
        return True, f"IBAN extrait absent du texte OCR (ressemblance {score:.2f})"
    return False, "ok"