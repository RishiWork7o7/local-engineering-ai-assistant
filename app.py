import streamlit as st
import ollama
import tempfile
import os
import hashlib
import json

from document_processor import build_document_index
from pdf_rag import search_pdf, search_question_number


# ---------- PAGE SETUP ----------

st.set_page_config(
    page_title="Local Engineering AI",
    page_icon="⚡"
)

st.title("⚡ Local Engineering AI")
st.caption(
    "Chat with your engineering notes locally using Ollama + RAG"
)


# ---------- PDF UPLOAD ----------

uploaded_file = st.file_uploader(
    "📎 Upload your notes",
    type=["pdf"]
)


if uploaded_file is not None:

    # ---------- GET PDF ----------

    file_bytes = uploaded_file.getvalue()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_file.write(file_bytes)
        temp_path = temp_file.name


    # ---------- CREATE UNIQUE PDF ID ----------

    file_hash = hashlib.md5(
        file_bytes
    ).hexdigest()

    os.makedirs(
        "indexes",
        exist_ok=True
    )

    index_path = f"indexes/{file_hash}.json"


    # ---------- LOAD OR BUILD INDEX ----------

    if os.path.exists(index_path):

        st.info(
            "📚 Loading existing document index..."
        )

        with open(
            index_path,
            "r",
            encoding="utf-8"
        ) as file:

            pdf_chunks = json.load(file)

    else:

        st.warning(
            "🧠 First-time document processing. "
            "Image or handwritten PDFs may take several minutes."
        )

        with st.spinner(
            "Reading text, handwriting, examples and diagrams..."
        ):

            pdf_chunks = build_document_index(
                temp_path,
                index_path
            )


    st.success(
        f"✅ {uploaded_file.name} is ready!"
    )


    # ---------- CHAT MEMORY ----------

    if "messages" not in st.session_state:

        st.session_state.messages = []


    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )


    # ---------- USER INPUT ----------

    question = st.chat_input(
        "Ask something from your notes..."
    )


    if question:

        # Save user message

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })


        with st.chat_message("user"):

            st.write(question)


        # ---------- RETRIEVAL ----------

        exact_results = search_question_number(
            question,
            pdf_chunks
        )


        if exact_results:

            results = exact_results

        else:

            results = search_pdf(
                question,
                pdf_chunks,
                top_k=3
            )


        # ---------- BUILD CONTEXT ----------

        context = ""

        for result in results:

            context += (
                f"\n--- PAGE {result['page']} ---\n"
                + result["text"]
            )


        # ---------- GENERATION PROMPT ----------

        prompt = f"""
You are a local engineering study assistant.

STUDENT REQUEST:
{question}

RETRIEVED MATERIAL FROM THE PDF:
{context}

Follow these rules carefully:

1. The retrieved PDF material is the authoritative source
for identifying what the student is asking about.

2. If the student asks you to SOLVE, ANSWER, CALCULATE,
DERIVE, PROVE, or EVALUATE a question/problem from the PDF:

   - Use the exact question from the retrieved PDF.
   - Then solve it yourself using your mathematical,
     engineering, and reasoning knowledge.
   - Show the solution step by step.
   - Preserve all values, equations and conditions from
     the original question exactly.
   - Do NOT refuse merely because the PDF contains the
     question but not its solution.

3. If the student asks to EXPLAIN or SUMMARIZE material
from the notes:

   - Base the explanation on the retrieved PDF material.
   - Do not invent topics or examples that are not present
     in the retrieved material.

4. If the PDF contains worked examples relevant to the
request, prefer those examples instead of inventing new ones.

5. If multiple methods, cases, types or approaches are
present in the retrieved material, include all relevant ones.

6. Never change numerical values from the original problem.

7. If part of the retrieved material contains [UNCLEAR],
do not invent the missing value.

8. If the student's request refers to a specific question
number, solve the exact retrieved question with that number.

9. Clearly distinguish between:
   - information taken from the PDF
   - calculations/reasoning you perform to solve the problem

Now respond to the student's request.
"""


        # ---------- AI ANSWER ----------

        with st.chat_message("assistant"):

            with st.spinner(
                "Searching notes..."
            ):

                response = ollama.chat(
                    model="llama3.2:3b",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                answer = response[
                    "message"
                ]["content"]


            st.write(answer)


            # ---------- SOURCES ----------

            pages = [
                str(result["page"])
                for result in results
            ]

            st.caption(
                "📚 Sources: Pages "
                + ", ".join(pages)
            )


        # Save AI response

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


else:

    st.info(
        "👆 Upload a PDF to start chatting with your notes."
    )