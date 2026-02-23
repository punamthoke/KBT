import streamlit as st
st.title("simple chatbot")

question=st.text_input("ask me anything")

if st.button("send"):
    st.write("you asked",question)
    st.write("chatbot is process reply soon")
