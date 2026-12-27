from pdf_rag import load_multimodal_pdf, search_pdf, render_pdf_page
from vision import analyze_page

pdf_path = "documents/PPT slide_Unit-3.pdf"

print("Loading PDF...")

chunks = load_multimodal_pdf(pdf_path)

question = input("\nAsk a question: ")

print("\nSearching notes...")

results = search_pdf(
    question,
    chunks,
    top_k=3
)

print("\nTop pages:")

for result in results:
    print(
        f"Page {result['page']} "
        f"- score {result['score']:.3f}"
    )


print("\nVisually checking the top 3 candidate pages...\n")

visual_results = []

for result in results[:3]:

    page_number = result["page"]

    print(f"Examining page {page_number}...")

    image_path = render_pdf_page(
        pdf_path,
        page_number
    )

    visual_information = analyze_page(
        image_path
    )

    visual_results.append({
        "page": page_number,
        "analysis": visual_information
    })


print("\n========== CANDIDATE PAGE ANALYSIS ==========\n")

for item in visual_results:

    print(f"\n===== PAGE {item['page']} =====\n")
    print(item["analysis"])

import ollama

candidate_text = ""

for item in visual_results:
    candidate_text += (
        f"\n\n===== PAGE {item['page']} =====\n"
        + item["analysis"]
    )


rerank_prompt = f"""
You are selecting the best page from engineering notes
for answering a student's question.

STUDENT QUESTION:
{question}

CANDIDATE PAGES:
{candidate_text}

Determine which ONE page most directly contains the
information needed to answer the student's question.

Do not choose a page merely because it discusses a
similar topic.

Prefer the page that contains:
- the exact concept asked about
- the relevant example
- the relevant formula
- the relevant numerical problem
- or the direct explanation requested

Return ONLY the page number.

Example output:
48
"""


rerank_response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": rerank_prompt
        }
    ]
)


selected_page = rerank_response["message"]["content"].strip()

print("\n==============================")
print("BEST PAGE:", selected_page)
print("==============================")