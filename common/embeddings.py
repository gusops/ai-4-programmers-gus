from common.runtime import ActivityError, client, timed

DIMENSION = 1536


def get_embeddings(texts):
    with timed("OpenAI embeddings"):
        response = client().embeddings.create(model="text-embedding-3-small", input=texts)
    vectors = [item.embedding for item in response.data]
    if len(vectors) != len(texts) or any(len(v) != DIMENSION for v in vectors):
        raise ActivityError("Unexpected embedding count or dimension.")
    return vectors
