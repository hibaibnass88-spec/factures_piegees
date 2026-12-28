# Installation en une commande (Windows PowerShell)
#   .\install.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".\venv\Scripts\python.exe")) {
    python -m venv venv
}
.\venv\Scripts\python.exe -m pip install --upgrade pip -q
.\venv\Scripts\python.exe -m pip install -r requirements.txt

if (-not (Test-Path ".\.env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Fichier .env créé : renseignez GEMINI_API_KEY et MODEL_NAME (ne jamais committer .env)."
}
Write-Host "Installation terminée. Vérification : .\venv\Scripts\python.exe -m unittest discover -s tests -v"
