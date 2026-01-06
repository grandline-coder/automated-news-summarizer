from transformers import pipeline
import nltk

nltk.download('punkt')

# Load summarization pipeline
summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

def summarize_text(text, max_len=150):
    if len(text.split()) < 50:
        return "Text too short to summarize."

    summary = summarizer(
        text,
        max_length=max_len,
        min_length=50,
        do_sample=False
    )

    return summary[0]['summary_text']
