from pypdf import PdfReader
import ollama
import math

pdf_path = "documents/PPT slide_Unit-3.pdf"
reader = PdfReader(pdf_path)

chunks = []

# Read each usable page separately
for page_number, page in enumerate(reader.pages, start=1):

    text = page.extract_text() or ""

    if len(text.strip()) > 50:
        chunks.append({
            "page": page_number,
            "text": text
        })

print("Usable pages:", len(chunks))


# Create embeddings
print("Creating embeddings...")

for chunk in chunks:

    response = ollama.embed(
        model="nomic-embed-text",
        input=chunk["text"]
    )

    chunk["embedding"] = response["embeddings"][0]

print("Embeddings created!")


def cosine_similarity(a, b):

    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(x * x for x in b))

    return dot / (magnitude_a * magnitude_b)


question = input("\nAsk something from the PDF: ")

question_response = ollama.embed(
    model="nomic-embed-text",
    input=question
)

question_embedding = question_response["embeddings"][0]


# Score every page
results = []

for chunk in chunks:

    score = cosine_similarity(
        question_embedding,
        chunk["embedding"]
    )

    results.append({
        "page": chunk["page"],
        "text": chunk["text"],
        "score": score
    })


# Highest score first
results.sort(
    key=lambda x: x["score"],
    reverse=True
)


# Show TOP 3 instead of only one
print("\n========== TOP RESULTS ==========\n")

for result in results[:3]:

    print("PAGE:", result["page"])
    print("SIMILARITY:", round(result["score"], 3))
    print(result["text"][:800])

    print("\n-----------------------------\n")

# -------- BUILD CONTEXT --------

context = ""

for result in results[:3]:
    context += f"\n--- PAGE {result['page']} ---\n"
    context += result["text"]


# -------- ASK LLAMA --------

prompt = f"""
You are an engineering study assistant.

Answer the student's question using ONLY the provided
notes from the PDF.

If the answer cannot be found in the provided notes,
say:
"I could not find enough information in the provided notes."

Explain the answer clearly for an engineering student.

QUESTION:
{question}

PDF NOTES:
{context}
"""


print("\nGenerating answer...\n")

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

answer = response["message"]["content"]


print("========== AI ANSWER ==========\n")

print(answer)


print("\n========== SOURCES ==========")

for result in results[:3]:
    print(
        f"Page {result['page']} "
        f"(similarity: {result['score']:.3f})"
    )