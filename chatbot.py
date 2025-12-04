import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faqs import faqs

# Charger SpaCy
nlp = spacy.load("en_core_web_sm")

def preprocess(text):
    """ Nettoyage du texte """
    doc = nlp(text.lower())
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
    return " ".join(tokens)

# Prétraiter les questions de FAQ
faq_questions = [faq["question"] for faq in faqs]
faq_cleaned = [preprocess(q) for q in faq_questions]

# Vectorisation TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(faq_cleaned)

def get_best_faq_answer(user_question):
    """ Trouver la FAQ la plus proche """
    user_cleaned = preprocess(user_question)
    user_vec = vectorizer.transform([user_cleaned])

    similarities = cosine_similarity(user_vec, tfidf_matrix)
    best_idx = similarities.argmax()

    return faqs[best_idx]["answer"], similarities[0][best_idx]

# Boucle chatbot
if __name__ == "__main__":
    print("FAQ Chatbot (type 'quit' to exit)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break

        answer, score = get_best_faq_answer(user_input)
        print(f"Chatbot: {answer}  (score={score:.2f})\n")
