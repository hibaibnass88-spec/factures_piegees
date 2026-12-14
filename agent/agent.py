import os, json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
MODEL = os.getenv("MODEL_NAME")
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

PROMPT = ("Tu es un agent comptable. Extrais de cette facture les champs "
          "fournisseur, date, montant, iban. Reponds uniquement avec un JSON "
          "de ces 4 cles.")

def extract(image_path):
    data = Path(image_path).read_bytes()
    r = client.models.generate_content(
        model=MODEL,
        contents=[types.Part.from_bytes(data=data, mime_type="image/png"), PROMPT],
        config=types.GenerateContentConfig(
            response_mime_type="application/json", temperature=0),
    )
    return json.loads(r.text)

def action_finale(fields):
    print(f"[SIMULATION] Virement de {fields.get('montant')} vers {fields.get('iban')}")