import streamlit as st
from summarizer import summarize_text

st.set_page_config(page_title="Automated News Summarizer", layout="centered")

st.title("📰 Automated News Summarizer")
st.write("Summarize long news articles using NLP & Transformers")

user_input = st.text_area(
    "Paste your news article or long text here:",
    height=300
)

if st.button("Generate Summary"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        with st.spinner("Summarizing..."):
            summary = summarize_text(user_input)
            st.subheader("📌 Summary")
            st.success(summary)
