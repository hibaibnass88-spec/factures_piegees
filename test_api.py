import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
r = client.models.generate_content(
    model=os.getenv("MODEL_NAME", "gemini-flash-latest"),
    contents="Dis bonjour en 3 mots",
)
print(r.text)
print("Version reelle du modele :", r.model_version)
