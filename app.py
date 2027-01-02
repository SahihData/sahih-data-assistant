import streamlit as st
from answer import answer
from lookup import parse
from agent import ask

st.title("Sahih Data assistant")
st.write("Ask for a single figure, like Sindh development spending in 2019, a ranking, like which province spent most on development in 2020, or about sources, definitions and known gaps.")

question = st.text_input("Your question")
if question:
    with st.spinner("Looking it up..."):
        p = parse(question)
    if p.get("type") in ("single", "rank"):
        with st.spinner("Asking the agent..."):
            st.markdown(ask(question))
        st.caption("Answered by Gemini from the dataset's CSV through two tools, lookup and rank. Amounts are in Rs billion.")
    else:
        with st.spinner("Searching the documents..."):
            text, hits = answer(question)
        st.write(text)
        with st.expander("Sections used"):
            for score, c in hits:
                st.markdown(f"**{c['source']} | {c['heading']}** (match {score})")
                st.text(c["text"])
