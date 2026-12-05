# Secure RAG Document Assistant

A local Retrieval-Augmented Generation (RAG) application that allows users to upload a PDF, ask questions about its contents, and receive answers with source references.

## Features

- PDF text extraction using PyPDF
- Text chunking with overlap
- Semantic embeddings using Sentence Transformers
- Persistent vector storage using ChromaDB
- Relevant document retrieval
- Local answer generation using Ollama and Llama 3.2
- Source citations with chunk IDs and retrieval distances
- Basic prompt-injection phrase detection
- Retrieval relevance filtering
- Streamlit user interface
- Basic error handling for Ollama connection failures and timeouts

## Tech Stack

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- ChromaDB
- Ollama
- Llama 3.2 (3B)

## Project Structure

```text
RAG-Evaluation-Platform/
├── data/
│   ├── documents/
│   └── chroma_db/
├── src/
│   ├── document_processor.py
│   ├── text_chunker.py
│   ├── embedding_generator.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   ├── rag_pipeline.py
│   └── test_*.py
├── evaluation/
├── app.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RAG-Evaluation-Platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Install Ollama from https://ollama.com.

Download the model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before asking questions.

## Run the Application

```bash
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal.

Upload a PDF, click **Process PDF**, enter a question, and click **Get Answer**.

## Run Tests

```bash
python -m src.test_pdf
python -m src.test_chunker
python -m src.test_embeddings
python -m src.test_vector_store
python -m src.test_retriever
python -m src.test_llm
python -m src.test_rag
python -m src.test_security
python -m src.test_retrieval_safety
```

## Security Notes

This project includes a basic phrase-based prompt-injection filter and retrieval-distance threshold. These are educational safeguards, not complete protection against prompt injection or malicious documents.

Do not use this prototype for sensitive or confidential documents without additional security controls.

## Current Limitations

- Supports one uploaded PDF at a time.
- Uses a local Ollama model.
- The prompt-injection filter checks a limited list of suspicious phrases.
- Retrieval distance threshold may need tuning for different documents.
- Source filename metadata currently uses `uploaded.pdf`.

## Future Improvements

- Multiple PDF support
- Improved prompt-injection detection
- More robust document-level source tracking
- RAG evaluation metrics
- Improved chunking and retrieval strategies
- Deployment with authentication

## Author

AI/ML Student | Python | Machine Learning | Generative AI
