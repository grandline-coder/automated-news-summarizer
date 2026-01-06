
# 📰 Automated News Summarizer

An NLP-powered web application that automatically summarizes long news articles and text documents into concise, meaningful summaries using Transformer-based models.

---

## 🚀 Project Overview

The **Automated News Summarizer** leverages state-of-the-art Natural Language Processing (NLP) techniques to help users quickly understand long-form content. Built using HuggingFace Transformers and deployed via Streamlit, this project demonstrates practical usage of abstractive text summarization in real-world scenarios.

---

## 🧠 Key Features

- Abstractive text summarization using Transformer models
- Handles long-form news articles and text blocks
- Clean and interactive Streamlit user interface
- Fast and accurate summaries preserving key context
- Modular and production-ready project structure

---

## 🛠️ Tech Stack

- **Language:** Python  
- **NLP Models:** HuggingFace Transformers (BART / T5)  
- **Framework:** Streamlit  
- **Libraries:** NLTK, Torch, Requests, BeautifulSoup  
- **Environment:** Python Virtual Environment (venv)

---

## 📐 Project Architecture

User Input (Text / Article)
→ Text Preprocessing  
→ Transformer-based Summarization Model  
→ Concise Summary Output  
→ Streamlit Web Interface  

---

## 📁 Folder Structure

```
automated-news-summarizer/
│
├── app.py              # Streamlit app
├── summarizer.py       # NLP summarization logic
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── sample_text.txt     # Sample input text
```

---

## 🧪 Virtual Environment Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Upgrade pip:

```bash
pip install --upgrade pip
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at:
```
http://localhost:8501
```

---

## 📌 Use Cases

- News article summarization  
- Blog and research content condensation  
- Faster information consumption  
- NLP and GenAI project demonstrations  

---

## 📈 Future Enhancements

- URL-based article extraction
- Model selection (BART vs T5)
- Word-count reduction metrics
- API version using FastAPI
- Deployment on Streamlit Cloud

