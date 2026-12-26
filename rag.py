import os
import re
from functools import lru_cache
import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import pipeline

MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")

RULES = """You help employees of a company. Answer the question in one or two sentences,
only with facts from the text. Include numbers and conditions.
If the text does not answer the question, say: I could not find this in the documents."""

embedder = SentenceTransformer("all-MiniLM-L6-v2")


def load_chunks(folder=DOCS):
    chunks = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8-sig") as f:
            parts = re.split(r"\n\s*\n", f.read().strip())
        title = parts[0].replace("# ", "")
        for text in parts[1:]:
            chunks.append({"source": name, "text": title + ": " + text})
    return chunks


chunks = load_chunks()
vectors = embedder.encode([c["text"] for c in chunks], normalize_embeddings=True)


def search(question, k=3):
    q = embedder.encode(question, normalize_embeddings=True)
    # vectors are normalized, so this is the cosine similarity
    scores = vectors @ q
    best = np.argsort(scores)[::-1][:k]
    return [chunks[i] for i in best]


@lru_cache
def load_model():
    return pipeline("text-generation", model=MODEL)


def ask(question):
    found = search(question)
    context = "\n\n".join(c["text"] for c in found)
    messages = [
        {"role": "system", "content": RULES},
        {"role": "user", "content": f"Text:\n{context}\n\nQuestion: {question}"},
    ]
    result = load_model()(messages, max_new_tokens=200, do_sample=False, return_full_text=False)
    return result[0]["generated_text"].strip(), found


if __name__ == "__main__":
    while True:
        try:
            question = input("Question (empty to stop): ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not question:
            break
        answer, found = ask(question)
        print(answer)
        print("Sources:", ", ".join(sorted({c["source"] for c in found})))
        print()
