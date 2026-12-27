import json
import ollama
import math


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(
        sum(x * x for x in a)
    )

    magnitude_b = math.sqrt(
        sum(x * x for x in b)
    )

    return dot / (magnitude_a * magnitude_b)


# Load detailed index
with open(
    "detailed_index_test.json",
    "r",
    encoding="utf-8"
) as file:
    pages = json.load(file)


print("Creating searchable embeddings...")

for page in pages:

    response = ollama.embed(
        model="nomic-embed-text",
        input=page["text"]
    )

    page["embedding"] = response["embeddings"][0]


question = input("\nAsk your question: ")


question_response = ollama.embed(
    model="nomic-embed-text",
    input=question
)

question_embedding = question_response["embeddings"][0]


results = []

for page in pages:

    score = cosine_similarity(
        question_embedding,
        page["embedding"]
    )

    results.append({
        "page": page["page"],
        "score": score
    })


results.sort(
    key=lambda x: x["score"],
    reverse=True
)


print("\n========== SEARCH RESULTS ==========\n")

for result in results[:5]:

    print(
        f"Page {result['page']} "
        f"- similarity {result['score']:.3f}"
    )