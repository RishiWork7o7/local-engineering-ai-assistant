from vision import analyze_page_detailed
import json

pdf_path = "documents/PPT slide_Unit-3.pdf"

print("Re-indexing page 37...")

text = analyze_page_detailed(
    pdf_path,
    37
)

data = {
    "page": 37,
    "text": text
}

with open(
    "page37_index.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        data,
        file,
        indent=2,
        ensure_ascii=False
    )

print("\nPage 37 indexing complete!")