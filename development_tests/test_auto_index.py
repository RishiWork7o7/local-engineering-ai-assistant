from document_processor import build_document_index

pdf_path = "documents/test.pdf"
index_path = "test_index.json"

print("Starting automatic document processing...\n")

index = build_document_index(
    pdf_path,
    index_path
)

print("\nPages indexed:", len(index))