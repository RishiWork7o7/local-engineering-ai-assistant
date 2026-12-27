import re
from pypdf import PdfReader
import ollama
import math
import fitz
import os
import json

def load_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    chunks = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if len(text.strip()) > 50:

            response = ollama.embed(
                model="nomic-embed-text",
                input=text
            )

            chunks.append({
                "page": page_number,
                "text": text,
                "embedding": response["embeddings"][0]
            })

    return chunks


def cosine_similarity(a, b):

    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(x * x for x in b))

    return dot / (magnitude_a * magnitude_b)


def search_pdf(question, chunks, top_k=3):

    response = ollama.embed(
        model="nomic-embed-text",
        input=question
    )

    question_embedding = response["embeddings"][0]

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

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:top_k]

def render_pdf_page(pdf_path, page_number):

        os.makedirs("page_images", exist_ok=True)

        document = fitz.open(pdf_path)

        page = document[page_number - 1]

        pixmap = page.get_pixmap(
            matrix=fitz.Matrix(4, 4)
        )

        output_path = f"page_images/temp_page_{page_number}.png"

        pixmap.save(output_path)

        document.close()

        return output_path

def load_multimodal_pdf(pdf_path, visual_index_path="final_visual_index.json"):

    reader = PdfReader(pdf_path)

    chunks = []

    # ---------- NORMAL TEXT PAGES ----------

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if len(text.strip()) > 50:

            response = ollama.embed(
                model="nomic-embed-text",
                input=text
            )

            chunks.append({
                "page": page_number,
                "text": text,
                "type": "text",
                "embedding": response["embeddings"][0]
            })


    # ---------- VISUAL / IMAGE PAGES ----------

    if os.path.exists(visual_index_path):

        with open(
            visual_index_path,
            "r",
            encoding="utf-8"
        ) as file:

            visual_pages = json.load(file)


        for item in visual_pages:

            response = ollama.embed(
                model="nomic-embed-text",
                input=item["text"]
            )

            chunks.append({
                "page": item["page"],
                "text": item["text"],
                "type": "vision",
                "embedding": response["embeddings"][0]
            })


    return chunks


def search_question_number(question, chunks):

    match = re.search(
        r'\b(?:q|question)\s*\.?\s*(\d+)\b',
        question,
        re.IGNORECASE
    )

    if not match:
        return None

    number = int(match.group(1))

    start_pattern = re.compile(
        rf'\bQ\s*\.?\s*{number}\b',
        re.IGNORECASE
    )

    next_pattern = re.compile(
        rf'\bQ\s*\.?\s*{number + 1}\b',
        re.IGNORECASE
    )

    for chunk in chunks:

        text = chunk["text"]

        start_match = start_pattern.search(text)

        if not start_match:
            continue

        start = start_match.start()

        next_match = next_pattern.search(
            text,
            start_match.end()
        )

        if next_match:
            end = next_match.start()
        else:
            end = len(text)

        question_text = text[start:end].strip()

        return [
            {
                "page": chunk["page"],
                "text": question_text,
                "score": 1.0
            }
        ]

    return None