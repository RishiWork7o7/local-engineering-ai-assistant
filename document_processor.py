from pypdf import PdfReader


def inspect_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text_pages = []
    vision_pages = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        text = page.extract_text() or ""

        character_count = len(text.strip())

        if character_count >= 100:

            text_pages.append({
                "page": page_number,
                "characters": character_count
            })

        else:

            vision_pages.append({
                "page": page_number,
                "characters": character_count
            })

    return text_pages, vision_pages


import json
import os
import ollama

from vision import analyze_page_detailed


def build_document_index(pdf_path, index_path):

    reader = PdfReader(pdf_path)

    indexed_pages = []

    total_pages = len(reader.pages)

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        print(
            f"Processing page {page_number}/{total_pages}..."
        )

        text = page.extract_text() or ""
        character_count = len(text.strip())


        # ---------- NORMAL TEXT PAGE ----------

        if character_count >= 100:

            page_content = text

            page_type = "text"


        # ---------- VISUAL PAGE ----------

        else:

            print(
                "  Low text detected -> using vision..."
            )

            page_content = analyze_page_detailed(
                pdf_path,
                page_number
            )

            page_type = "vision"


        # ---------- EMBEDDING ----------

        embedding_response = ollama.embed(
            model="nomic-embed-text",
            input=page_content
        )

        indexed_pages.append({
            "page": page_number,
            "type": page_type,
            "text": page_content,
            "embedding":
                embedding_response["embeddings"][0]
        })


        # Save progress after every page

        with open(
            index_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                indexed_pages,
                file,
                ensure_ascii=False
            )


        print(
            f"  Page {page_number} indexed as {page_type}."
        )


    print("\nDOCUMENT INDEX COMPLETE!")

    return indexed_pages