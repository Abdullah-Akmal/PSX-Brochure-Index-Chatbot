# PSX Index Brochure Chatbot

A full-stack Retrieval-Augmented Generation (RAG) chatbot for Pakistan Stock Exchange (PSX) index methodology brochures.

This project enables users to ask natural language questions about PSX indices such as:

- KSE100
- KMI30
- MII30
- PSXDIV20
- BKTI
- NBPPGI
- UPP9
- and other PSX index methodology documents

The chatbot retrieves relevant document chunks using semantic search and generates contextual answers using Google's Gemini API.

---

# Features

- PDF ingestion pipeline
- Semantic chunking
- Embedding generation
- ChromaDB vector storage
- Semantic retrieval
- Gemini-powered answers
- FastAPI backend
- Flask frontend
- Modern AI chat UI
- Local vector database
- Multi-document search
- RAG architecture

---

# Architecture

```text
Frontend (Flask)
        ↓
FastAPI Backend
        ↓
Retriever
        ↓
ChromaDB Vector Store
        ↓
Embeddings
        ↓
Gemini API
```

---

# Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Flask |
| Backend | FastAPI |
| Vector DB | ChromaDB |
| Embeddings | Sentence Transformers |
| LLM | Gemini API |
| PDF Parsing | PyMuPDF |
| Runtime | UV |
| Language | Python 3.11+ |

---

# Project Structure

```text
PSX Index Brochure Chatbot/
│
├── backend/
│   └── app/
│       ├── main.py
│       │
│       ├── rag/
│       │   ├── ingest.py
│       │   ├── chunker.py
│       │   ├── embeddings.py
│       │   ├── retriever.py
│       │   └── vectorstore.py
│       │
│       └── llm/
│           ├── gemini_client.py
│           └── prompts.py
│
├── frontend/
│   ├── app.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       ├── style.css
│       └── app.js
│
├── data/
│   └── chroma/
│
├── PSX Index brochures/
│
├── .env
├── pyproject.toml
└── README.md
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/psx-index-chatbot.git

cd psx-index-chatbot
```

---

## 2. Install UV

### Windows

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Mac/Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## 3. Create Virtual Environment

```bash
uv venv
```

Activate environment:

### Windows

```powershell
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
uv add fastapi uvicorn flask requests chromadb pymupdf python-dotenv sentence-transformers google-genai numpy pandas
```

---

## 5. Add Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Get API key from:

https://aistudio.google.com/app/apikey

---

## 6. Add PDF Brochures

Place all PSX brochure PDFs inside:

```text
PSX Index brochures/
```

---

## 7. Ingest Documents

Run ingestion pipeline:

```bash
uv run python -m backend.app.rag.ingest
```

This process will:

- extract PDF text
- chunk documents
- create embeddings
- store vectors in ChromaDB

---

# Running the Application

You must run both:

- FastAPI backend
- Flask frontend

---

## Start Backend

Open terminal:

```bash
cd backend

uvicorn app.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger docs:

```text
http://127.0.0.1:8000/docs
```

---

## Start Frontend

Open second terminal:

```bash
cd frontend

python app.py
```

Frontend runs at:

```text
http://127.0.0.1:5000
```

---

# Example Questions

- What is the objective of KMI30?
- How does KSE100 select constituents?
- What is the free float methodology?
- How is PSXDIV20 weighted?
- What is the rebalancing schedule of MII30?
- What is the base value of KSE100?

---

# RAG Workflow

```text
User Question
      ↓
Semantic Retrieval
      ↓
Relevant Chunks Retrieved
      ↓
Prompt Construction
      ↓
Gemini Response Generation
      ↓
Answer Returned
```

---

# Current Limitations

- No streaming responses yet
- No authentication
- No persistent chat history
- Limited citation support
- Gemini free-tier quota limitations

---

# Recommended Future Improvements

## Backend

- Hybrid retrieval
- Metadata filtering
- Reranking
- Async retrieval
- Redis caching

## Frontend

- Markdown rendering
- Streaming UI
- Chat history
- Source citations
- Better mobile responsiveness

## AI

- Replace Gemini with Ollama for local inference
- Add reranker models
- Improve chunking strategy
- Add conversational memory

---

# Recommended Local LLM Upgrade

For development stability, replacing Gemini with Ollama is recommended.

Suggested models:

- llama3.2
- mistral
- phi3

Benefits:

- no API limits
- offline inference
- lower latency
- zero cost

---

# License

MIT License

---

# Author

Abdullah Akmal
---

# Acknowledgements

- Pakistan Stock Exchange (PSX)
- ChromaDB
- FastAPI
- Flask
- Google Gemini
- Sentence Transformers