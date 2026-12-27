from vision import analyze_page_detailed
import json
import os

pdf_path = "documents/PPT slide_Unit-3.pdf"
index_path = "final_visual_index.json"

# Load previous progress if it exists
if os.path.exists(index_path):

    with open(
        index_path,
        "r",
        encoding="utf-8"
    ) as file:

        indexed_pages = json.load(file)

else:
    indexed_pages = []


completed_pages = {
    item["page"] for item in indexed_pages
}


for page_number in range(32, 78):

    # Skip pages already completed
    if page_number in completed_pages:

        print(
            f"Page {page_number} already indexed - skipping."
        )

        continue


    print(
        f"\n========== PAGE {page_number}/77 =========="
    )


    analysis = analyze_page_detailed(
        pdf_path,
        page_number
    )


    indexed_pages.append({
        "page": page_number,
        "text": analysis
    })


    # SAVE AFTER EVERY PAGE

    with open(
        index_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            indexed_pages,
            file,
            indent=2,
            ensure_ascii=False
        )


    print(
        f"Page {page_number} indexed and saved."
    )


print("\n================================")
print("FINAL VISUAL INDEX COMPLETE!")
print("================================")