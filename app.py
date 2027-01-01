import streamlit as st
from answer import answer
from lookup import parse, lookup, rank

st.title("Sahih Data assistant")
st.write("Ask for a single figure, like Sindh development spending in 2019, a ranking, like which province spent most on development in 2020, or about sources, definitions and known gaps.")

question = st.text_input("Your question")
if question:
    with st.spinner("Looking it up..."):
        p = parse(question)
    if p.get("type") == "rank":
        st.markdown(rank(p))
        st.caption("Ranked on each province's own actual; the Finance Division figure is used only where that's missing. Amounts are in Rs billion.")
    elif p.get("type") == "single" and p.get("province"):
        st.markdown(lookup(p))
        st.caption("Figures come straight from the dataset's CSV. Amounts are in Rs billion.")
    else:
        with st.spinner("Searching the documents..."):
            text, hits = answer(question)
        st.write(text)
        with st.expander("Sections used"):
            for score, c in hits:
                st.markdown(f"**{c['source']} | {c['heading']}** (match {score})")
                st.text(c["text"])
