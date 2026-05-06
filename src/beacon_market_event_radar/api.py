# API FastAPI pour le moteur Beacon Market Event Radar
import os
from fastapi import FastAPI, Query
from fastapi.responses import HTMLResponse
from genesis_core import ResultContract
from .radar import scan_events

app = FastAPI(
    title="Beacon Market Event Radar API",
    description="Moteur de Détection & Veille d'Événements de Marché",
    version="1.0.0"
)

TEMPLATE_PATH = os.path.join(os.path.dirname(__file__), "templates", "index.html")

@app.get("/", response_class=HTMLResponse)
def index():
    # sert la page d'accueil avec flux d'evenements
    if os.path.exists(TEMPLATE_PATH):
        with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Beacon API - Interface non trouvee</h1>"

@app.get("/health")
def health():
    return {"status": "ok", "engine": "Beacon", "version": "1.0.0"}

@app.get("/api/v1/scan", response_model=ResultContract)
def get_scan(company_name: str = Query("Airbus")):
    return scan_events(company_name)
