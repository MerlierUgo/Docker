from fastapi import FastAPI
import pandas as pd
import random

app = FastAPI()

@app.get("/")
def root():
    return {"status": "L'API IA est en ligne sur Docker !"}

@app.post("/predict")
def predict(surface: int, pieces: int):
    # Simulons une prédiction de prix immobilier
    # Dans un vrai projet, ici tu ferais : model.predict([[surface, pieces]])
    prix_estime = (surface * 3000) + (pieces * 15000)
    
    return {
        "input": {"surface": surface, "pieces": pieces},
        "prix_estime": prix_estime,
        "devise": "EUR"
    }