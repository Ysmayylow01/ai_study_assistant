# 🧠 AI Study Assistant (Offline)

**AI Study Assistant** — bu Python we Streamlit bilen döredilen offline programma, okuw we iş netijeliligini ýokarlandyrmak üçin niýetlenendir. Programma tekst girizmek ýa-da PDF ýüklemek bilen **summary**, **flashcards**, we **quiz (Cloze questions)** döredýär.  

Offline-da işleýär, ýagny internet gerek däl (bir gezek modeli ýükläp almak talap edilýär).  

---

## ⚡ Aýratynlyklar

- 📘 **Summary**: Girizilen tekstin esasy pikirlerini awtomatik çykarýar.  
- 🧾 **Flashcards**: Tekstden esasy maglumatlary front/back görnüşinde görkezýär.  
- ❓ **Quiz (Cloze questions)**: Textiň içine boşluk goýulyp soraglar döredilýär.  
- 📂 **PDF Support**: Teksti PDF-den çekip alýar.  
- 🖥️ **Streamlit UI**: Owadan we interaktiw web interfeys.  
- 💾 **Offline**: HuggingFace modeli bir gezek ýükläp bolansoň, ähli iş internet gerek däl.

---

## 🛠 Talaplar

- Python 3.8+  
- Pip  
- Paketler:

```bash
pip install -r requirements.txt
```

**Requirements.txt :**
```
streamlit
transformers
torch
nltk
PyPDF2
sentencepiece
```

---

## 🚀 Setup (Başlangyç)

1. Repo clone ediň ýa-da faýllary `ai_study_assistant/` içine goýuň.  
2. Virtual environment döredip işlediň:

```bash
cd ai_study_assistant
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

3. Modeli bir gezek ýükläň:

```bash
python download_models.py
```

4. Streamlit bilen programmy işlediň:

```bash
streamlit run main.py
```

---

## 📝 Ulanyş

1. Tekst ýa-da PDF saýlaň.  
2. “Analyze” düwmesine basyň.  
3. Sag tarapy summary, flashcards we quiz görersiňiz.  
4. Flashcards we quiz soraglaryny **expander** bilen açyp bilersiňiz.  

---

## 💡 Maslahatlar

- Başda kiçi tekst bilen synap başlaň.  
- Model uly bolsa (~1.6GB), CPU-da haýal işlemegi mümkin.  
- Virtual memory (pagefile) ýeterlik bolmaly.  
- Flashcards we quiz interaktiw görnüşde ulanyp, öwrenmegi ýeňilleşdirýär.

---

## 🗂 Faýl Strukturası

```
ai_study_assistant/
├── data/models/          # HuggingFace modeli
├── download_models.py    # Modeli ýükläp local saklaýar
├── summarizer.py         # Tekst gysgaçyl modeli
├── quiz_generator.py     # Quiz generator
├── flashcard_maker.py    # Flashcard generator
├── pdf_utils.py          # PDF parser
├── main.py               # Streamlit UI
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧑‍💻 Geljekde goşup boljaklar

- Spaced Repetition / Anki stili flashcards  
- Text-to-Speech bilen audio okamak  
- Interaktiw quiz (user-click doğru/ýalňyş)  
- Local tiny LLM bilen awtomatik sorag-jogap generator  

---

## 📜 License

MIT License

