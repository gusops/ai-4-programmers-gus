import faiss
import numpy as np

from common.embeddings import DIMENSION, get_embeddings
from common.runtime import run


def get_embedding(text):
    return get_embeddings([text])[0]


def main():
    texts = [
        "The Godfather is a classic mafia crime drama",
        "Inception explores dreams within dreams",
        "The Shawshank Redemption is a story about hope and friendship",
    ]
    index = faiss.IndexFlatL2(DIMENSION)
    index.add(np.array(get_embeddings(texts), dtype="float32"))
    question = "Tell me about a prison movie"
    query = get_embedding(question)
    _, indices = index.search(np.array([query], dtype="float32"), len(texts))
    matches = [texts[position] for position in indices[0]]
    for text in matches:
        print(text)
    return "search_results.json", {"query": question, "matches": matches}


if __name__ == "__main__":
    run(__file__, main)
