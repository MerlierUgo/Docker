# Image de base légère avec Python
FROM python:3.10-slim

# On définit le dossier de travail interne
WORKDIR /app

# On installe les dépendances en premier (pour gagner du temps au build)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# On copie le code de l'API
COPY app.py .

# On expose le port de FastAPI
EXPOSE 8000

# Commande pour lancer l'API
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]