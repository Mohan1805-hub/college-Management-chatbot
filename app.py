import streamlit as st
from chatbot import ask_question

st.title("🎓 College Management Chatbot")

question = st.text_input(
    "Ask a question"
)

if st.button("Submit"):
    answer = ask_question(question)
    st.write(answer)