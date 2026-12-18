
import re
import math
from collections import Counter


def tokenize(text):
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def create_embeddings(chunks):

    documents = [
        tokenize(chunk["text"])
        for chunk in chunks
    ]

    total_documents = len(documents)

    vocabulary = sorted({
        word
        for document in documents
        for word in document
    })

    embeddings = []

    for document in documents:

        word_counts = Counter(document)
        total_words = len(document)

        vector = []

        for word in vocabulary:

            tf = word_counts[word] / total_words if total_words else 0

            document_frequency = sum(
                1 for doc in documents if word in doc
            )

            idf = math.log(
                (1 + total_documents) / (1 + document_frequency)
            ) + 1

            vector.append(tf * idf)

        embeddings.append(vector)

    return vocabulary, embeddings

def search_similar_chunks(query, chunks, vocabulary, embeddings, top_k=3):

    import math

    query_words = tokenize(query)

    query_vector = []

    for word in vocabulary:
        query_vector.append(query_words.count(word))

    def cosine_similarity(vector1, vector2):

        dot_product = sum(
            a * b for a, b in zip(vector1, vector2)
        )

        norm1 = math.sqrt(sum(a * a for a in vector1))
        norm2 = math.sqrt(sum(b * b for b in vector2))

        if norm1 == 0 or norm2 == 0:
            return 0

        return dot_product / (norm1 * norm2)

    results = []

    for chunk, embedding in zip(chunks, embeddings):

        score = cosine_similarity(query_vector, embedding)

        results.append({
            "chunk": chunk,
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
