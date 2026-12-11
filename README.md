# Personal Python Question-Answering Chatbot

A small NLP-based chatbot that answers beginner Python questions from a predefined knowledge base.

## Features
- Natural-language question input
- TF-IDF vectorization and cosine-similarity matching
- Displays the closest answer from the knowledge base
- Friendly fallback when it cannot find a confident match
- Streamlit interface

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
streamlit run app.py
```
Open the local URL shown in the terminal (usually http://localhost:8501).

## How it works
1. A user types a Python question.
2. The question and stored questions are converted into TF-IDF vectors.
3. Cosine similarity finds the closest knowledge-base question.
4. The chatbot returns its associated answer if the match is strong enough.

## Extend it
Add more question-answer pairs to `knowledge_base.py`. Keep questions clear and answers accurate. This starter chatbot retrieves prepared answers; it is not a generative AI model.
