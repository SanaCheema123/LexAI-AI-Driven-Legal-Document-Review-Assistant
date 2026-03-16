# AI Legal Document Review Assistant — Project Structure

## Overview
An AI-powered legal document review tool with a **Flask REST API** backend and a **Streamlit** frontend, supporting 6 analysis features: Summarise, Risk Analysis, Clause Extraction, Obligations, Q&A, and Document Comparison.

---

## Directory Layout

```
ai-legal-doc-review/
│
├── .env.example                  # Environment variable template
├── requirements.txt              # Python dependencies
│
├── config/
│   ├── __init__.py
│   └── settings.py               # Central config (loads from .env)
│
├── backend/                      # Flask REST API
│   ├── __init__.py               # App factory (create_app)
│   │
│   ├── api/
│   │   ├── health/routes.py      # GET /health/ — health check
│   │   ├── documents/routes.py   # CRUD for document management
│   │   └── review/routes.py      # All AI analysis endpoints
│   │
│   ├── core/
│   │   ├── document_parser.py    # PDF/DOCX/TXT/XLSX/PPTX → text
│   │   ├── llm_client.py         # Gemini / OpenAI abstraction
│   │   └── vector_store.py       # ChromaDB semantic search
│   │
│   ├── services/
│   │   ├── document_service.py   # Ingest, chunk, index, metadata
│   │   └── review_service.py     # Orchestrates all AI tasks
│   │
│   └── utils/
│       └── prompt_templates.py   # 6 legal review LLM prompts
│
├── frontend/                     # Streamlit UI
│   ├── app.py                    # Main app + sidebar router
│   │
│   ├── pages/
│   │   ├── home.py               # Dashboard
│   │   ├── upload.py             # Document upload
│   │   ├── documents.py          # Document library
│   │   ├── summarise.py          # Executive summary
│   │   ├── qa.py                 # Natural language Q&A
│   │   ├── risks.py              # Risk analysis + chart
│   │   ├── clauses.py            # Clause extractor
│   │   ├── obligations.py        # Obligations tracker
│   │   └── compare.py            # Side-by-side comparison
│   │
│   ├── components/
│   │   └── doc_selector.py       # Reusable document picker widget
│   │
│   └── utils/
│       └── api_client.py         # HTTP wrapper for Flask API
│
├── tests/
│   ├── conftest.py
│   ├── api/test_documents.py     # API endpoint tests
│   └── unit/test_document_parser.py
│
├── scripts/
│   ├── run_api.py                # Start Flask API
│   ├── run_ui.py                 # Start Streamlit UI
│   └── reset_db.py               # Reset all data (dev)
│
├── data/
│   ├── uploads/                  # Stored uploaded files
│   ├── chroma_db/                # ChromaDB persistent vector store
│   └── processed/                # Document metadata JSON
│
└── docs/
    └── PROJECT_STRUCTURE.md      # This file
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/health/` | Health check |
| POST | `/api/v1/documents/upload` | Upload document |
| GET | `/api/v1/documents/` | List all documents |
| GET | `/api/v1/documents/{id}` | Get document metadata |
| DELETE | `/api/v1/documents/{id}` | Delete document |
| GET | `/api/v1/review/summarise/{id}` | Executive summary |
| GET | `/api/v1/review/risks/{id}` | Risk analysis |
| GET | `/api/v1/review/clauses/{id}` | Clause extraction |
| GET | `/api/v1/review/obligations/{id}` | Obligation extraction |
| POST | `/api/v1/review/qa/{id}` | Q&A (body: `{"question": "..."}`) |
| POST | `/api/v1/review/compare` | Compare two documents |

---

## Quick Start

```bash
# 1. Setup
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY or OPENAI_API_KEY

# 2. Install
pip install -r requirements.txt

# 3. Run API (Terminal 1)
python scripts/run_api.py

# 4. Run UI (Terminal 2)
python scripts/run_ui.py
# or: streamlit run frontend/app.py

# 5. Open browser
# UI:   http://localhost:8501
# Docs: http://localhost:5000/docs
```

---

## Tech Stack

- **LLM**: Google Gemini 1.5 Flash / OpenAI GPT-4o-mini
- **Vector DB**: ChromaDB (local persistent)
- **API Framework**: Flask + Flask-RESTX (Swagger auto-docs)
- **UI**: Streamlit
- **Document Parsing**: pdfplumber, python-docx, openpyxl, python-pptx
- **Testing**: pytest
