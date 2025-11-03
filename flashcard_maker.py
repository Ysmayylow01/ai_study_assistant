# flashcard_maker.py
from nltk.tokenize import sent_tokenize, word_tokenize
import nltk
nltk.download('punkt', quiet=True)

def extract_flashcards(text, max_cards=10):
    sentences = sent_tokenize(text)
    cards = []
    for s in sentences:
        words = word_tokenize(s)
        if len(words) < 6:
            continue
        front = " ".join(words[:5]) + "..."
        back = s.strip()
        cards.append({"front": front, "back": back})
        if len(cards) >= max_cards:
            break
    return cards
