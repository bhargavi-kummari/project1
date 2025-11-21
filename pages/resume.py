import streamlit as st
import requests
uploaded_file1 = st.file_uploader("Choose a PDF file", type="pdf")
question1 = st.chat_input("Ask question regarding the resume")
if "conversation" not in st.session_state:
    st.session_state["conversation"]=[]
for value in st.session_state["conversation"]:
    with st.chat_message("role"):
        st.write(value["data"])

    
if question1:
    if uploaded_file1 is None:
        st.error("Please upload a resume file first.")
    else:
        files = {"file": (uploaded_file1.name, uploaded_file1.getvalue(), uploaded_file1.type)}
        payload = {"question1": question1}
        st.session_state["conversation"].append({"role":"user","data":question1})
        with st.chat_message("user"):
            st.write(question1)

        response = requests.post("https://kummari.app.n8n.cloud/webhook/b2f92ee6-630f-4ccb-aa8b-90ab47ae191d",
        data=payload, files=files)
        
        reply=response.text
        st.session_state["conversation"].append({"role":"assistant","data":reply})
        with st.chat_message("assistant"):
            st.write(reply)