from faqs import faq_questions, faq_answers
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

app = Flask(__name__)

# === 1. FAQ : questions & réponses ===
faq_questions = [
    "What are your opening hours?",
    "How can I contact support?",
    "What is your refund policy?",
    "Where is your company located?",
    "Do you offer online services?"
]

faq_answers = [
    "We are open Monday to Friday, from 9 AM to 6 PM.",
    "You can contact support at support@example.com.",
    "Refunds are available within 30 days of purchase.",
    "Our company is located in Paris, France.",
    "Yes, we offer several online services. Contact us for more details."
]

# === 2. Préparation TF-IDF ===
vectorizer = TfidfVectorizer()
faq_matrix = vectorizer.fit_transform(faq_questions)

def find_best_answer(user_question: str) -> str:
    """Retourne la meilleure réponse pour la question utilisateur."""
    user_vec = vectorizer.transform([user_question])
    sims = cosine_similarity(user_vec, faq_matrix)[0]
    best_idx = int(np.argmax(sims))
    best_score = sims[best_idx]

    # Seuil pour dire "je ne comprends pas"
    if best_score < 0.25:
        return "I'm not sure I understand. Could you rephrase your question?"

    return faq_answers[best_idx]


# === 3. Routes Flask ===
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_question = data.get("question", "")
    answer = find_best_answer(user_question)
    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)

# NLP imports
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Charger les questions / réponses FAQ
from faqs import faq_questions, faq_answers

# === Préparation du modèle TF-IDF ===
vectorizer = TfidfVectorizer()
faq_matrix = vectorizer.fit_transform(faq_questions)

def find_best_answer(user_question: str) -> str:
    """
    Calcule la similarité cosinus entre la question de l'utilisateur
    et les questions de la FAQ, et renvoie la meilleure réponse.
    """
    ...
