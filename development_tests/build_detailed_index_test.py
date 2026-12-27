from vision import analyze_page_detailed
import json

pdf_path = "documents/PPT slide_Unit-3.pdf"

indexed_pages = []

for page_number in range(32, 41):

    print(f"\nProcessing page {page_number}/40...")

    analysis = analyze_page_detailed(
        pdf_path,
        page_number
    )

    indexed_pages.append({
        "page": page_number,
        "text": analysis
    })

    print(f"Page {page_number} complete.")


with open(
    "detailed_index_test.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        indexed_pages,
        file,
        indent=2,
        ensure_ascii=False
    )


print("\n==============================")
print("Detailed test index complete!")
print("==============================")