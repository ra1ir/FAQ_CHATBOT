# FAQ Chatbot (NLP + Flask)

Ce projet est un chatbot simple qui répond à des questions fréquentes (FAQ) via une interface web.

## Fonctionnement

- Les questions/réponses de la FAQ sont définies dans `faqs.py`.
- Les questions sont vectorisées avec **TF-IDF** (`sklearn.TfidfVectorizer`).
- On calcule la similarité cosinus entre la question utilisateur et chaque question de la FAQ.
- On renvoie la réponse associée à la question la plus similaire.
- Une interface web (HTML/CSS/JS) permet de chatter avec le bot (`app.py` avec Flask).

## Installation

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
