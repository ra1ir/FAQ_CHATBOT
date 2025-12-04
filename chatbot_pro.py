from sentence_transformers import SentenceTransformer, util

# FAQ Questions & Answers
faq_questions = [
    "hello",
     "what is codealpha",
    "What are your opening hours?",
    "How can I contact support?",
    "What is your refund policy?",
    "Where is your company located?"
]

faq_answers = [
     "hey what can i do for you?",
    "CodeAlpha is a platform that offers virtual internships and other tools for students and aspiring professionals to gain real-world experience in technology fields like web development, machine learning, and app development. It provides four-week structured programs where students work on projects with guidance, alongside tools like an AI-powered resume scanner and a code playground. ",
    "We are open Monday to Friday, from 9 AM to 6 PM.",
    "You can contact support at support@example.com.",
    "Refunds are available within 30 days of purchase.",
    "Our company is located in Paris, France."
]

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Compute embeddings
faq_embeddings = model.encode(faq_questions, convert_to_tensor=True)

def chatbot_answer(user_question):
    user_embedding = model.encode(user_question, convert_to_tensor=True)
    scores = util.pytorch_cos_sim(user_embedding, faq_embeddings)

    best_idx = scores.argmax().item()
    best_score = scores[0][best_idx].item()

    # Threshold for "I don't understand"
    if best_score < 0.40:
        return "I'm not sure I understand. Could you rephrase?"

    return faq_answers[best_idx]


# Chat loop
print("✨ AI FAQ Chatbot (type 'quit' to exit) ✨")

while True:
    question = input("You: ")

    if question.lower() in ["quit", "exit", "bye"]:
        print("Bot: Goodbye! 👋")
        break

    answer = chatbot_answer(question)
    print("Bot:", answer)
