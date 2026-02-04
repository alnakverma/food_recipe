import streamlit as st
import requests

st.title("🍳 Recipe Chatbot")

query = st.text_input("Enter ingredients:")

if st.button("Get Recipe"):
    res = requests.post(
        "http://127.0.0.1:5000/chat",
        json={"query": query}
    )

    st.write(res.json()["answer"])
