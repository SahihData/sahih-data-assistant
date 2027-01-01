import os
import json
import hashlib
import numpy as np
from google import genai
from google.genai import types
from chunks import load_chunks

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-embedding-001"
CACHE = "embeddings.json"

def embed(texts, task):
    vectors = []
    for i in range(0, len(texts), 50):
        result = client.models.embed_content(
            model=MODEL,
            contents=texts[i:i + 50],
            config=types.EmbedContentConfig(task_type=task),
        )
        vectors += [e.values for e in result.embeddings]
    return np.array(vectors)

chunks = load_chunks()
texts = [c["heading"] + "\n" + c["text"] for c in chunks]
fingerprint = hashlib.sha256("\n\n".join(texts).encode()).hexdigest()

saved = None
if os.path.exists(CACHE):
    with open(CACHE) as f:
        saved = json.load(f)

if saved and saved["fingerprint"] == fingerprint:
    doc_vectors = np.array(saved["vectors"])
else:
    doc_vectors = embed(texts, "RETRIEVAL_DOCUMENT")
    with open(CACHE, "w") as f:
        json.dump({"fingerprint": fingerprint, "vectors": doc_vectors.tolist()}, f)

def search(question, k=3):
    q = embed([question], "RETRIEVAL_QUERY")[0]
    scores = doc_vectors @ q / (np.linalg.norm(doc_vectors, axis=1) * np.linalg.norm(q))
    best = scores.argsort()[::-1][:k]
    return [(round(float(scores[i]), 3), chunks[i]) for i in best]

if __name__ == "__main__":
    for score, c in search("Where does the KP FY2018 figure come from?"):
        print(score, c["source"], "|", c["heading"])
