import streamlit as st
from chatbot import PythonChatbot

st.set_page_config(page_title="Python Q&A Chatbot", page_icon="🐍", layout="centered")
st.title("🐍 Personal Python Q&A Chatbot")
st.write("Ask a question about Python programming. I'll find the closest answer in my knowledge base.")

@st.cache_resource
def load_chatbot():
    return PythonChatbot()

bot = load_chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! Ask me anything about Python basics, loops, functions, OOP, or libraries."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("For example: What is a Python dictionary?")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    answer, score, matched_question = bot.get_response(question)
    with st.chat_message("assistant"):
        st.markdown(answer)
        if matched_question:
            st.caption(f"Matched knowledge-base question: {matched_question} · similarity: {score:.2f}")
    st.session_state.messages.append({"role": "assistant", "content": answer})

with st.sidebar:
    st.subheader("About this project")
    st.write("NLP-based retrieval using TF-IDF and cosine similarity.")
    st.write("This chatbot returns prepared answers; it does not generate new answers like an LLM.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
