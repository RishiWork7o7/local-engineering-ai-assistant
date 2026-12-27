# ⚡ Local Engineering AI Assistant

A fully local AI-powered engineering study assistant that allows students to upload PDFs, search their notes intelligently, analyze text and visual content, and ask questions using locally running AI models.

The application runs locally using **Ollama**, meaning document processing and AI inference can be performed directly on the user's computer.

## 🚀 Features

- 💬 Local AI chatbot powered by Ollama
- 📄 Upload and analyze PDF documents
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔎 Semantic search using embeddings
- 👁️ Vision-based analysis of image-heavy PDF pages
- ✍️ Improved handling of handwritten notes using high-resolution page crops
- 🔢 Extraction of formulas, numerical values and worked examples
- 📝 Exact exam-question retrieval such as `Q6` or `Question 11`
- 📚 Source page references in responses
- 💾 Automatic document indexing and caching
- 🔒 Local document processing
- 🌐 Streamlit web interface

## 🧠 How It Works

```text
                 Upload PDF
                     │
                     ▼
              Document Processor
                     │
            ┌────────┴────────┐
            │                 │
            ▼                 ▼
     Extractable Text    Visual / Scanned Page
            │                 │
            │                 ▼
            │           Vision Model
            │                 │
            │        High-resolution crops
            │                 │
            └────────┬────────┘
                     ▼
              Document Index
                     │
                     ▼
                 Embeddings
                     │
                     ▼
              Semantic Search
                     │
                     ▼
               Relevant Pages
                     │
                     ▼
                  Local LLM
                     │
                     ▼
             Answer + Sources
```

For exam-paper queries such as **"Answer Question 6"**, the application can use exact question-number matching instead of relying only on semantic similarity.

## 🛠️ Tech Stack

- **Python**
- **Ollama**
- **Llama 3.2 3B** — text generation
- **Qwen2.5-VL 3B** — visual document understanding
- **nomic-embed-text** — embeddings
- **Streamlit** — web interface
- **PyPDF** — PDF text extraction
- **PyMuPDF** — PDF rendering and high-resolution page processing

## 📁 Project Structure

```text
Local-AI-Assistant/
│
├── app.py
├── chatbot.py
├── document_processor.py
├── pdf_rag.py
├── vision.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
└── development_tests/
```

Generated indexes, uploaded documents, page images and temporary files are excluded from the repository.

## ⚙️ Installation

### 1. Install Ollama

Install Ollama from its official website.

### 2. Download the required models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
ollama pull qwen2.5vl:3b
```

### 3. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Local-AI-Assistant
```

### 4. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local Streamlit URL shown in the terminal.

## 💡 Example Use Cases

Upload engineering notes and ask:

```text
Explain the working of the circuit shown in these notes.
```

Upload an exam paper and ask:

```text
Answer Question 6.
```

Ask about a topic:

```text
Explain successive division using the examples from my notes.
```

Or ask for a numerical problem:

```text
Solve the numerical example related to this topic.
```

## 🔍 Document Processing

The application automatically examines each PDF page.

Pages containing sufficient machine-readable text are processed directly using text extraction.

Pages with little extractable text can be processed using a vision model. High-resolution page sections help improve recognition of small text, handwritten notes, equations and numerical examples.

The resulting content is converted into embeddings and stored in a document-specific local index.

When the same document is uploaded again, its cached index can be reused instead of rebuilding it.

## 🔐 Privacy

The project is designed around local AI inference.

PDF processing, embeddings and LLM inference can run locally through Ollama, allowing documents to remain on the user's machine during normal local operation.

## ⚠️ Limitations

- Small local language models can make reasoning or calculation mistakes.
- Handwriting recognition depends on image quality and handwriting clarity.
- Complex equations and very small numerical text may occasionally be misread.
- Initial indexing of image-heavy PDFs can be computationally expensive.
- AI-generated answers should be verified for high-stakes academic or engineering calculations.

## 🛣️ Future Improvements

Potential future improvements include:

- Hybrid keyword + semantic retrieval
- Better mathematical reasoning models
- Multiple-document knowledge bases
- Interactive PDF page previews
- Improved equation/OCR extraction
- Conversation persistence
- Model selection from the UI
- More efficient visual indexing

## 🎯 What I Learned

Building this project introduced practical experience with:

- Large Language Models
- Local AI inference
- Retrieval-Augmented Generation
- Embeddings and semantic search
- Multimodal AI
- Vision-language models
- PDF processing
- Prompt engineering
- Python application architecture
- Streamlit
- Document indexing and caching
- Debugging multi-stage AI pipelines

## 📌 Project Status

**Version 1.0 — Working prototype**

The project currently supports local PDF ingestion, automatic document indexing, semantic retrieval, visual document processing, exact exam-question retrieval and AI-generated answers with source-page references.