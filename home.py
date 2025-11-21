import streamlit as st
st.title("AI Conversational Chatbot")
st.write("Choose the type of chat you want to start:")

st.page_link("pages/research.py",label="research paper chat")
st.page_link("pages/resume.py",label="resume chat")