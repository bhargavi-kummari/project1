import streamlit as st
import requests

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
question = st.chat_input("ask questions regarding research")
if "conversation1" not in st.session_state:
    st.session_state["conversation1"]=[]
for value in st.session_state["conversation1"]:
    with st.chat_message("role"):
        st.write(value["data"])
    
if question:
    if uploaded_file is None:
        st.error("Please upload a research file first.")
    else:
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
        payload = {"question": question}
        st.session_state["conversation1"].append({"role":"user","data":question})
        with st.chat_message("user"):
            st.write(question)
        response = requests.post("https://kummari.app.n8n.cloud/webhook/3e33f037-15ac-4d3e-aa59-99368fd2c8b5",
        data=payload, files=files)
        
        reply=response.text.strip()
        st.session_state["conversation1"].append({"role":"assistant","data":reply})
        with st.chat_message("assistant"):
            st.write(reply)