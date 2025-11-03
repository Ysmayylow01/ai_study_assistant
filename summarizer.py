# summarizer.py
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import os

MODEL_DIR = "./data/models/bart"

# Pipeline diňe bir gezek başlatmak üçin fonksiýa
_summarizer = None

def get_summarizer():
    global _summarizer
    if _summarizer is None:
        if os.path.isdir(MODEL_DIR):
            _summarizer = pipeline(
                "summarization",
                model=MODEL_DIR,
                tokenizer=MODEL_DIR,
                device=-1  # CPU; eger GPU bolsa device=0
            )
        else:
            # Eger model yok bolsa, synag üçin kiçi summarization fallback
            _summarizer = None
    return _summarizer

def summarize_text(text, max_length=130, min_length=30):
    summarizer = get_summarizer()
    if summarizer is None:
        # Fallback: teksti kiçi bölüp iň möhüm cümleleri almak (very simple)
        sentences = text.split(".")
        short = ". ".join(sentences[:3])
        return short if short else text[:500]
    out = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
    return out[0]['summary_text']
