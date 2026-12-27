from pdf_rag import render_pdf_page
from vision import analyze_page

pdf_path = "documents/PPT slide_Unit-3.pdf"

print("Rendering page 37...")

image_path = render_pdf_page(
    pdf_path,
    37
)

print("Examining page 37 with vision AI...\n")

analysis = analyze_page(image_path)

print("========== PAGE 37 ANALYSIS ==========\n")
print(analysis)