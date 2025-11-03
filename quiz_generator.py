# quiz_generator.py
import random
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
nltk.download('punkt', quiet=True)

def generate_cloze_questions(text, max_questions=5):
    sentences = sent_tokenize(text)
    questions = []
    used = 0
    for s in sentences:
        words = word_tokenize(s)
        # Üçden köp sözi bolmaly
        if len(words) < 6:
            continue
        # stolga meňzeş diýip düzgün: ortaça uly söz saýla
        candidate_words = [w for w in words if w.isalpha() and len(w) > 4]
        if not candidate_words:
            candidate_words = [w for w in words if w.isalpha()]
        if not candidate_words:
            continue
        answer = random.choice(candidate_words)
        question_text = s.replace(answer, "_____")
        # Create multiple choice alternatives (simple: random words from sentence + answer)
        alternatives = {answer}
        while len(alternatives) < 4 and len(alternatives) < len(words):
            alt = random.choice(words)
            if alt.isalpha():
                alternatives.add(alt)
        alternatives = list(alternatives)
        random.shuffle(alternatives)
        questions.append({
            "question": question_text,
            "answer": answer,
            "choices": alternatives
        })
        used += 1
        if used >= max_questions:
            break
    return questions
