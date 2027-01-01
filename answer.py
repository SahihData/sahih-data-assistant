import sys
from search import client, search

def answer(question):
    hits = search(question, k=5)
    context = "\n\n".join(
        f"[{c['source']} | {c['heading']}]\n{c['text']}" for _, c in hits
    )
    prompt = f"""Answer the question using only the sections below.
After each fact, name the file it came from in brackets, like [budget/codebook.md].
If the sections don't answer it, say you don't know. Don't guess.

{context}

Question: {question}"""
    reply = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    return reply.text, hits

    text, hits = answer(question)
    print(text)
