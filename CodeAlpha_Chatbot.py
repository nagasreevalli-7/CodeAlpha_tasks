import nltk
nltk.download('punkt', quiet=True)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from datetime import datetime

# ✅ Dataset (improved)
questions = [
    "what is artificial intelligence",
    "define ai",
    "explain ai",

    "what is api",
    "define api",
    "what does api mean",

    "what is bmi",
    "define bmi",
    "how to calculate bmi",

    "who is trump",
    "tell me about trump"
]

answers = [
    "AI stands for Artificial Intelligence.",
    "AI stands for Artificial Intelligence.",
    "AI is simulation of human intelligence.",

    "API stands for Application Programming Interface.",
    "API stands for Application Programming Interface.",
    "API allows communication between software.",

    "BMI is Body Mass Index.",
    "BMI is Body Mass Index.",
    "BMI is calculated using height and weight.",

    "Donald Trump is a US politician and former president.",
    "Donald Trump is a US politician and former president."
]

# ✅ Vectorizer
vectorizer = TfidfVectorizer(ngram_range=(1,2))
X = vectorizer.fit_transform(questions)

# ✅ Basic responses (smart handling)
def basic_responses(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return "Hey there! 👋"

    if "your name" in user_input:
        return "I am your simple chatbot."

    if "date" in user_input:
        return str(datetime.now().date())

    return None

# ✅ Main chatbot logic
def get_response(user_input):
    # check basic responses first
    basic = basic_responses(user_input)
    if basic:
        return basic

    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)

    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    # confidence check
    if best_score < 0.3:
        return "I don't understand that yet 😅"

    return answers[best_match_index]

# ✅ Chat loop
print("Chatbot is running... (type 'exit' to stop)")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye! 👋")
        break

    response = get_response(user_input)
    print("Bot:", response)