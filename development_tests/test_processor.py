from document_processor import inspect_pdf

pdf_path = "documents/PPT slide_Unit-3.pdf"

text_pages, vision_pages = inspect_pdf(
    pdf_path
)

print("\nTEXT PAGES:")
print([
    item["page"]
    for item in text_pages
])

print("\nVISION PAGES:")
print([
    item["page"]
    for item in vision_pages
])

print("\nSUMMARY")

print(
    "Text pages:",
    len(text_pages)
)

print(
    "Vision pages:",
    len(vision_pages)
)