import ollama

images = [
    "page_images/crops/page_37_top.png",
    "page_images/crops/page_37_middle.png",
    "page_images/crops/page_37_bottom.png"
]

names = ["TOP", "MIDDLE", "BOTTOM"]

for name, image_path in zip(names, images):

    print(f"\n========== {name} ==========\n")

    response = ollama.chat(
        model="qwen2.5vl:3b",
        messages=[
            {
                "role": "user",
                "content": """
Carefully inspect this enlarged section of an engineering
lecture page.

Your job is TRANSCRIPTION, not summarization.

Read everything visible from top to bottom.

Pay special attention to:
- handwritten text
- questions
- worked examples
- numbers
- decimal points
- equations
- division steps
- subscripts and superscripts
- mathematical symbols

For every example or question, reproduce:
1. The complete question.
2. Every numerical value.
3. Every calculation/step visible.
4. The final answer, if visible.

Do not replace the content with a general explanation.

If you cannot confidently read a character or number,
write [UNCLEAR] rather than guessing.
""",
                "images": [image_path]
            }
        ]
    )

    print(response["message"]["content"])