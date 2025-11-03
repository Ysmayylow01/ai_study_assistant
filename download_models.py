from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import os

MODEL_NAME = "facebook/bart-large-cnn"
SAVE_DIR = "./data/models/bart"

os.makedirs(SAVE_DIR, exist_ok=True)

print(f"Downloading {MODEL_NAME} ... (this requires internet and may be large)")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

tokenizer.save_pretrained(SAVE_DIR)
model.save_pretrained(SAVE_DIR)

print("Saved model and tokenizer to", SAVE_DIR)
