def render_pdf_page(pdf_path, page_number):

    os.makedirs("page_images", exist_ok=True)

    document = fitz.open(pdf_path)

    page = document[page_number - 1]

    pixmap = page.get_pixmap(
        matrix=fitz.Matrix(4, 4)
    )

    output_path = f"page_images/temp_page_{page_number}.png"

    pixmap.save(output_path)

    document.close()

    return output_path