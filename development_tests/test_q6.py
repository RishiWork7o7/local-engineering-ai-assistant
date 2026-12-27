import json

from pdf_rag import search_question_number


index_path = "indexes/ce12c9a925d075d1decc20219c3677ee.json"

with open(
    index_path,
    "r",
    encoding="utf-8"
) as file:

    chunks = json.load(file)


results = search_question_number(
    "Answer question 6",
    chunks
)

print("\n========== FOUND QUESTION ==========\n")

if results:

    print("Page:", results[0]["page"])
    print()
    print(results[0]["text"])

else:

    print("Question not found.")