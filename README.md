# 🐍 Personal Python Question-Answering Chatbot

## Project Overview

The Personal Python Question-Answering Chatbot is an NLP-based chatbot developed using Python. It helps users get answers to common Python programming questions through an interactive web-based dashboard.

The chatbot uses Natural Language Processing (NLP) techniques to understand user queries and retrieve the most relevant answers from a predefined Python knowledge base.

## Live Demo
 **Try the Chatbot Here:**

[Click Here to Open Live Chatbot](https://projectpythonchatbot-mpefkxyr4t9p4y83jdsxkd.streamlit.app/)

## Features

- Interactive chatbot dashboard using Streamlit.
- Answers questions related to Python programming.
- NLP-based question matching.
- TF-IDF vectorization for text processing.
- Cosine Similarity to find the closest matching question.
- Predefined Python programming knowledge base.
- User-friendly chat interface.
- Fallback response for unmatched questions.

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Natural Language Processing (NLP)

## Project Structure

```text
project_python_chatbot/
│
├── app.py
├── chatbot.py
├── knowledge_base.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/Aakansha-s1/project_python_chatbot.git
```

### Step 2: Navigate to Project Folder

```bash
cd project_python_chatbot
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Application

```bash
streamlit run app.py
```

### Step 5: Open Dashboard

Open your browser and visit:

http://localhost:8501

## How It Works

1. User enters a Python-related question.
2. The chatbot converts the question into numerical features using TF-IDF.
3. Cosine Similarity compares the question with stored questions.
4. The closest matching question is selected.
5. The chatbot displays the corresponding answer.
6. If no suitable match is found, a fallback response is displayed.

## Example Questions

- What is Python?
- What are Python variables?
- What is a function?
- What is OOP?
- What is inheritance?
- What is a Python dictionary?
- What is exception handling?
- What is the difference between a list and a tuple?

## Project Objective

To develop an interactive Python programming assistant that helps beginners understand basic Python concepts through a question-answering system.

## Future Enhancements

- Integration with advanced AI language models.
- Expansion of the Python knowledge base.
- Voice-based question input.
- Support for multiple programming languages.
- Improved natural language understanding.

## Author

**Aakansha**

GitHub: [Aakansha-s1](https://github.com/Aakansha-s1)

Project Repository: [Personal Python Chatbot](https://github.com/Aakansha-s1/project_python_chatbot)

Live Application: [Try Chatbot](https://projectpythonchatbot-mpefkxyr4t9p4y83jdsxkd.streamlit.app/)

---

** If you find this project useful, don't forget to star the repository!
