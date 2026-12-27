from vision import analyze_page_detailed

pdf_path = "documents/PPT slide_Unit-3.pdf"

page_number = 37

print("Detailed analysis starting...\n")

result = analyze_page_detailed(
    pdf_path,
    page_number
)

print(result)