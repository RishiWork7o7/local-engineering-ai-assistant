from pypdf import PdfReader

pdf_path = "documents/PPT slide_Unit-3.pdf"

reader = PdfReader(pdf_path)

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    print(
        f"Page {page_number}: "
        f"{len(text)} characters"
    )