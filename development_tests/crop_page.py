import pymupdf
import os

pdf_path = "documents/PPT slide_Unit-3.pdf"
page_number = 37

os.makedirs("page_images/crops", exist_ok=True)

document = pymupdf.open(pdf_path)
page = document[page_number - 1]

rect = page.rect

sections = {
    "top": pymupdf.Rect(
        0,
        0,
        rect.width,
        rect.height / 3
    ),

    "middle": pymupdf.Rect(
        0,
        rect.height / 3,
        rect.width,
        2 * rect.height / 3
    ),

    "bottom": pymupdf.Rect(
        0,
        2 * rect.height / 3,
        rect.width,
        rect.height
    )
}

for name, area in sections.items():

    pixmap = page.get_pixmap(
        matrix=pymupdf.Matrix(5, 5),
        clip=area
    )

    output = (
        f"page_images/crops/"
        f"page_{page_number}_{name}.png"
    )

    pixmap.save(output)

    print("Saved:", output)

document.close()