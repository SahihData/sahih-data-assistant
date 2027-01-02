import streamlit as st
from agent import ask

st.title("Sahih Data assistant")
st.write("Ask for a single figure, like Sindh development spending in 2019, a ranking, like which province spent most on development in 2020, or about sources, definitions and known gaps.")

question = st.text_input("Your question")
if question:
    with st.spinner("Thinking..."):
        st.markdown(ask(question))
    st.caption("Answered by Gemini using three tools: lookup, rank and document search. Amounts are in Rs billion.")