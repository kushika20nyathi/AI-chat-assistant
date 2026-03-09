import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-pro")

st.title("💬 AI Chat Assistant")
st.write("Ask me anything — I remember the whole conversation!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            history = "\n".join([
                f"{m['role'].upper()}: {m['content']}"
                for m in st.session_state.messages
            ])
            response = model.generate_content(
                f"You are a helpful, friendly assistant. Here is the conversation so far:\n{history}"
            )
            st.markdown(response.text)
            st.session_state.messages.append({
                "role": "assistant",
                "content": response.text
            })