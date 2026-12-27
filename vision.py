import ollama
import time
import pymupdf
import os

def analyze_page(image_path):

    response = ollama.chat(
        model="qwen2.5vl:3b",
        messages=[
            {
                "role": "user",

                "content": """
Analyze this engineering notes page carefully.

Extract and describe:

1. Page title and headings.
2. Important explanatory text.
3. Formulas and equations.
4. Numerical values and units.
5. Worked examples.
6. Questions shown on the page.
7. Diagrams, circuits, graphs and tables.
8. Relationships shown visually.

Pay special attention to engineering diagrams.

If a number or symbol cannot be read confidently,
write [UNCLEAR] instead of guessing.

Do not add information that is not supported by the page.
""",

                "images": [image_path]
            }
        ]
    )

    return response["message"]["content"]



def analyze_page_detailed(pdf_path, page_number):

    os.makedirs("page_images/crops", exist_ok=True)

    document = pymupdf.open(pdf_path)
    page = document[page_number - 1]

    rect = page.rect

    sections = {
        "top": pymupdf.Rect(
            0, 0,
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

    analyses = []

    for name, area in sections.items():

        print(
            f"  Reading page {page_number} "
            f"- {name} section..."
        )

        image_path = (
            f"page_images/crops/"
            f"temp_{page_number}_{name}.png"
        )

        pixmap = page.get_pixmap(
            matrix=pymupdf.Matrix(5, 5),
            clip=area
        )

        pixmap.save(image_path)

        prompt = """
Your job is to create an accurate searchable transcription
of this section of engineering notes.

DO NOT summarize the page.

Transcribe as much visible information as possible.

You MUST preserve:

- headings and subheadings
- printed text
- handwritten text
- complete question statements
- complete worked examples
- all numerical values
- decimal numbers
- binary, octal, decimal and hexadecimal numbers
- subscripts and superscripts
- formulas and equations
- calculation steps
- intermediate results
- final answers
- labels inside diagrams and tables

For numerical examples, preserve the actual numbers exactly.

For example, do NOT write:
"There is an example of decimal-to-binary conversion."

Instead write something like:
"Example: Convert (25)10 to binary"
and include the visible calculation steps.

Read from top to bottom.

Do not explain the topic.
Do not shorten examples.
Do not replace examples with summaries.
Do not invent missing information.

If one character cannot be read confidently, use [UNCLEAR]
only for that character or value and continue transcribing
the rest.
"""

        analysis = None

        for attempt in range(2):

            try:

                response = ollama.chat(
                    model="qwen2.5vl:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt,
                            "images": [image_path]
                        }
                    ],
                    options={
                        "temperature": 0,
                        "num_predict": 1200
                    }
                )

                analysis = response["message"]["content"]
                break

            except ollama.ResponseError as error:

                print(
                    f"  Vision error on {name}: {error}"
                )

                if attempt == 0:
                    print("  Retrying...")
                    time.sleep(2)

        if analysis is None:
            analysis = (
                "[Vision analysis failed for this section]"
            )

        analyses.append(
            f"\n--- {name.upper()} SECTION ---\n"
            + analysis
        )

    document.close()

    return "\n".join(analyses)