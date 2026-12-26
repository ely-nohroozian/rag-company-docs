import streamlit as st
from rag import ask

st.title("Company documents assistant")

question = st.text_input("Your question").strip()

if question:
    with st.spinner("Searching..."):
        answer, found = ask(question)
    st.write(answer)
    st.subheader("Text used")
    for c in found:
        st.write(f"**{c['source']}**: {c['text']}")
