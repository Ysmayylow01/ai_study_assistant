import streamlit as st
from summarizer import summarize_text
from quiz_generator import generate_cloze_questions
from flashcard_maker import extract_flashcards
from pdf_utils import extract_text_from_pdf

st.set_page_config(page_title="AI Study Assistant", layout="wide", page_icon="🧠")

st.markdown("<h1 style='text-align: center; color: #4B8BBE;'>🧠 AI Study Assistant (Offline)</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: grey;'>Teksti ýaz ýa-da PDF ýükle — programma summary, quiz we flashcards berýär.</p>", unsafe_allow_html=True)
st.write("---")

mode = st.radio("Input görnüşi:", ["Text", "Upload PDF"], horizontal=True)

input_text = ""
if mode == "Text":
    input_text = st.text_area("Teksti giriz:", height=250, placeholder="Munu giriziň...")
else:
    uploaded = st.file_uploader("PDF faýl saýla", type=["pdf"])
    if uploaded is not None:
        with st.spinner("PDF-dan tekst alynýar..."):
            input_text = extract_text_from_pdf(uploaded)

if st.button("Analyze") and input_text:
    with st.spinner("Summarizing..."):
        summary = summarize_text(input_text)

    # Columns layout
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📘 Summary")
        st.markdown(f"<div style='background-color:#F0F2F6; padding:10px; border-radius:10px'>{summary}</div>", unsafe_allow_html=True)

        st.subheader("🧾 Flashcards")
        cards = extract_flashcards(summary)
        for i, c in enumerate(cards):
            with st.expander(f"Card {i+1}"):
                st.markdown(f"**Front:** {c['front']}")
                st.markdown(f"**Back:** {c['back']}")

    with col2:
        st.subheader("❓ Quiz (Cloze questions)")
        qs = generate_cloze_questions(summary)
        for i, q in enumerate(qs):
            with st.expander(f"Q{i+1}"):
                st.markdown(f"**Question:** {q['question']}")
                for j, choice in enumerate(q['choices']):
                    st.markdown(f"- ({chr(65+j)}) {choice}")
                st.markdown(f"**Answer:** {q['answer']}")

else:
    st.info("Tekst goýup ýa-da PDF ýükle we 'Analyze' bas.")
