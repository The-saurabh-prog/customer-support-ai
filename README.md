# Multi-Agent AI Customer Support Assistant

A capstone project implementing a multi-agent AI customer support system using Retrieval-Augmented Generation (RAG).

## Architecture

- **Frontend** — React-based customer support chat interface
- **Backend** — FastAPI server with multi-agent orchestration
- **RAG Pipeline** — ChromaDB vector store + sentence-transformers embeddings
- **Knowledge Base** — Company policy PDFs (TechMart Electronics)

## Project Structure

```
customer-support-ai/
├── frontend/          # React frontend
│   ├── components/    # Reusable UI components
│   ├── pages/         # Page-level components
│   ├── hooks/         # Custom React hooks
│   ├── services/      # API service layer
│   └── styles/        # CSS / styling
├── backend/           # FastAPI backend
│   ├── api/           # API route handlers
│   ├── agents/        # LLM agent definitions
│   ├── rag/           # RAG ingest & retrieval
│   ├── embeddings/    # Embedding utilities
│   ├── vectorstore/   # Persistent ChromaDB storage
│   ├── database/      # Database connectors
│   ├── models/        # Pydantic / DB models
│   └── main.py        # FastAPI entry point
├── knowledge_base/    # Source PDF documents
├── datasets/          # Training / evaluation data
├── requirements.txt   # Python dependencies
└── README.md
```

## Quick Start

```bash
# Create & activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Ingest knowledge base into vector store
python backend/rag/ingest.py

# Test retrieval pipeline
python backend/rag/test_retrieve.py

# Start API server
uvicorn backend.main:app --reload
```

## Tech Stack

| Layer       | Technology                              |
|-------------|-----------------------------------------|
| LLM         | OpenAI GPT / LangChain agents          |
| Embeddings  | sentence-transformers/all-MiniLM-L6-v2  |
| Vector DB   | ChromaDB (persistent)                   |
| Backend     | FastAPI + Uvicorn                        |
| Database    | MongoDB (via pymongo)                    |
| Frontend    | React                                   |
