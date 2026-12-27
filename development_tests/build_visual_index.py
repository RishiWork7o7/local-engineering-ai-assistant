import pymupdf
import ollama
import json
import os

pdf_path = "documents/PPT slide_Unit-3.pdf"

document = pymupdf.open(pdf_path)

visual_pages = []

os.makedirs("page_images", exist_ok=True)

for page_number in range(32, len(document) + 1):

    print(
        f"Processing page {page_number}/{len(document)}..."
    )

    page = document[page_number - 1]

    pixmap = page.get_pixmap(
        matrix=pymupdf.Matrix(3, 3)
    )

    image_path = (
        f"page_images/index_page_{page_number}.png"
    )

    pixmap.save(image_path)

    response = ollama.chat(
        model="qwen2.5vl:3b",
        messages=[
            {
                "role": "user",
                "content": """
Read this engineering lecture page carefully.

Create a searchable description of the page.

Include:
- title
- headings
- important concepts
- formulas
- important numerical values
- examples
- questions
- diagrams
- circuits
- graphs
- tables
- important technical keywords

Do not give a general summary only.
Include terminology that a student might use
when searching for information from this page.

If something is unclear, do not guess.
""",
                "images": [image_path]
            }
        ]
    )

    description = response["message"]["content"]

    visual_pages.append({
        "page": page_number,
        "text": description
    })


document.close()


with open(
    "visual_index.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        visual_pages,
        file,
        indent=2,
        ensure_ascii=False
    )


print("\nVisual index complete!")
print(
    f"Indexed {len(visual_pages)} image-based pages."
)