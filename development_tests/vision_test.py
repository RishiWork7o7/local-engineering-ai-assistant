import ollama

image_path = "page_images/page_35_HD.png"

print("AI is examining the HD version of page 35...\n")

response = ollama.chat(
    model="qwen2.5vl:3b",
    messages=[
        {
            "role": "user",
            "content": """
Analyze this engineering lecture page in detail.

Do NOT just summarize the main topic.

Work through the page from top to bottom and report:

1. The page title and headings.
2. ALL readable explanatory text.
3. ALL formulas and equations exactly as visible.
4. ALL numerical values, units, variables and symbols.
5. Every worked example, including:
   - question
   - given values
   - calculation
   - final answer
6. Every practice/question statement visible on the page.
7. Every diagram, graph, table or circuit and what its labels show.

Be especially careful with numbers, decimal points, subscripts,
superscripts and mathematical symbols.

If something cannot be read confidently, write [UNCLEAR]
instead of guessing.

Do not omit examples or questions.
Do not add information that is not visible on the page.
""",
            "images": [image_path]
        }
    ]
)

print(response["message"]["content"])