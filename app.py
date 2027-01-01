import streamlit as st
from answer import answer

st.title("Sahih Data assistant")
st.write("Ask about Pakistan's provincial budget and fiscal panel datasets: sources, definitions and known gaps.")

question = st.text_input("Your question")
if question:
    with st.spinner("Looking it up..."):
        text, hits = answer(question)
    st.write(text)
    with st.expander("Sections used"):
        for score, c in hits:
            st.markdown(f"**{c['source']} | {c['heading']}** (match {score})")
            st.text(c["text"])
