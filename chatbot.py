from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from knowledge_base import QA_PAIRS

class PythonChatbot:
    """Retrieval chatbot that selects the closest prepared Python Q&A."""

    def __init__(self, threshold=0.16):
        self.questions = [item["question"] for item in QA_PAIRS]
        self.answers = [item["answer"] for item in QA_PAIRS]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.question_matrix = self.vectorizer.fit_transform(self.questions)
        self.threshold = threshold

    def get_response(self, user_question):
        question = user_question.strip()
        if not question:
            return "Please type a Python question.", 0.0, None

        user_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(user_vector, self.question_matrix).flatten()
        best_index = int(scores.argmax())
        best_score = float(scores[best_index])

        if best_score < self.threshold:
            return ("I don't have a confident answer for that yet. Try asking about Python basics, "
                    "loops, functions, OOP, exceptions, lists, dictionaries, NumPy or Pandas.",
                    best_score, None)

        return self.answers[best_index], best_score, self.questions[best_index]
