# ⚖️ LexAI — AI-Driven Legal Document Review Assistant

> **Intelligent legal document analysis powered by OpenRouter AI, Flask REST API & Streamlit**

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?style=flat-square&logo=flask)
![Streamlit](https://img.shields.io/badge/Streamlit-1.37-red?style=flat-square&logo=streamlit)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-orange?style=flat-square)
![OpenRouter](https://img.shields.io/badge/OpenRouter-AI_Engine-purple?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📋 Table of Contents

1. [Project Overview](#-project-overview)
2. [Key Features](#-key-features)
3. [Tech Stack](#-tech-stack)
4. [Project Structure](#-project-structure)
5. [Getting Started](#-getting-started)
6. [Configuration](#-configuration)
7. [API Reference](#-api-reference)
8. [Frontend Pages](#-frontend-pages)
9. [Supported File Formats](#-supported-file-formats)
10. [Architecture](#-architecture)
11. [Screenshots](#-screenshots)
12. [Roadmap](#-roadmap)
13. [Disclaimer](#-disclaimer)

---

## 🎯 Project Overview

**LexAI** is a full-stack AI-powered legal document review platform that enables legal professionals, law firms, and businesses to instantly analyse, summarise, and extract insights from legal documents using state-of-the-art large language models.

Instead of spending hours manually reviewing contracts, NDAs, lease agreements, and other legal documents, LexAI automates the most time-consuming aspects of legal review — identifying risks, extracting clauses, tracking obligations, and answering specific questions — all within seconds.

### Who Is This For?

| User | Use Case |
|------|----------|
| 👨‍⚖️ Lawyers & Solicitors | Rapid contract review, clause comparison |
| 🏢 Corporate Legal Teams | Due diligence, vendor contract analysis |
| 💼 Business Owners | Understanding contracts before signing |
| 🎓 Law Students | Document analysis and learning tool |
| 🏦 Finance & Compliance | Risk identification and regulatory review |

---

## ✨ Key Features

### 1. 📋 Document Summarisation
Generates a structured executive summary including:
- Document type classification (Contract, NDA, Lease, ToS, etc.)
- All parties involved with roles
- Key dates and deadlines
- Core obligations and rights
- Governing law and jurisdiction
- Term and duration

### 2. ⚠️ AI Risk Analysis
Comprehensive risk scanning that identifies:
- Overall risk level (Low / Medium / High / Critical)
- Numerical risk score out of 100
- Individual risks with severity ratings and categories
- Missing standard clauses (e.g., Force Majeure, Dispute Resolution)
- Specific recommendations for each risk
- Visual risk charts (bar chart + pie chart by category)

### 3. 📌 Clause Extractor
Automatically identifies and classifies all legal clauses:
- 15+ clause types (Confidentiality, Liability, IP, Termination, Payment, etc.)
- Standard vs. Non-Standard clause detection
- Verbatim clause text extraction
- Page references
- Negotiation notes for unfavourable clauses
- Missing standard clause alerts

### 4. 📅 Obligations Tracker
Extracts every party obligation in a structured format:
- Party-level obligation assignment
- Deadlines and timeframes
- Triggering conditions
- Consequences of breach
- Filterable by party
- Exportable table view

### 5. ❓ Natural Language Q&A
Ask any question about the document in plain English:
- Semantically retrieves the most relevant document sections
- Provides direct answers with confidence levels (High / Medium / Low)
- Cites exact source references from the document
- Flags caveats and ambiguities
- Suggests related topics for further exploration
- Includes 10 pre-built example legal questions

### 6. 🔍 Document Comparison
Side-by-side AI comparison of two documents:
- Similarity score (0–100)
- Key differences by category with significance ratings
- Clauses unique to each document
- Shared clauses identification
- Recommendation on which version is more favourable
- Visual difference breakdown

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **LLM Engine** | OpenRouter AI | Access to 100+ AI models via single API |
| **Default Model** | `openai/gpt-oss-20b:free` | Legal document analysis |
| **Vector Store** | ChromaDB | Semantic document chunk retrieval |
| **API Framework** | Flask + Flask-RESTX | REST API with auto Swagger docs |
| **Frontend** | Streamlit | Interactive web UI |
| **Document Parsing** | pdfplumber, python-docx, openpyxl, python-pptx | Multi-format text extraction |
| **Charts** | Plotly | Interactive risk visualisations |
| **Config** | python-dotenv | Environment-based configuration |
| **Testing** | pytest | Unit and API tests |

---

## 📁 Project Structure

```
ai-legal-doc-review/
│
├── 📄 .env                          # Your environment variables (create from .env.example)
├── 📄 .env.example                  # Environment variable template
├── 📄 requirements.txt              # All Python dependencies
├── 📄 .gitignore                    # Git ignore rules
│
├── ⚙️  config/
│   ├── __init__.py
│   └── settings.py                  # Central config — loads from .env
│
├── 🔧 backend/                      # Flask REST API
│   ├── __init__.py                  # App factory (create_app)
│   │
│   ├── api/
│   │   ├── health/
│   │   │   └── routes.py            # GET /health/ — API health check
│   │   ├── documents/
│   │   │   └── routes.py            # Document CRUD endpoints
│   │   └── review/
│   │       └── routes.py            # All 6 AI analysis endpoints
│   │
│   ├── core/
│   │   ├── document_parser.py       # PDF/DOCX/TXT/XLSX/PPTX → plain text
│   │   ├── llm_client.py            # OpenRouter / Gemini / OpenAI abstraction
│   │   └── vector_store.py          # ChromaDB semantic search wrapper
│   │
│   ├── services/
│   │   ├── document_service.py      # Ingest, chunk, index & metadata management
│   │   └── review_service.py        # Orchestrates all AI analysis tasks
│   │
│   └── utils/
│       └── prompt_templates.py      # 6 specialised legal review LLM prompts
│
├── 🖥️  frontend/                    # Streamlit UI
│   ├── app.py                       # Main app entry point + sidebar router
│   │
│   ├── pages/
│   │   ├── home.py                  # Dashboard & feature overview
│   │   ├── upload.py                # Document upload page
│   │   ├── documents.py             # Document library & management
│   │   ├── summarise.py             # Executive summary page
│   │   ├── qa.py                    # Natural language Q&A page
│   │   ├── risks.py                 # Risk analysis + charts
│   │   ├── clauses.py               # Clause extractor page
│   │   ├── obligations.py           # Obligations tracker page
│   │   └── compare.py               # Document comparison page
│   │
│   ├── components/
│   │   └── doc_selector.py          # Reusable document picker widget
│   │
│   └── utils/
│       └── api_client.py            # HTTP client wrapper for Flask API
│
├── 🧪 tests/
│   ├── conftest.py                  # Shared pytest fixtures
│   ├── api/
│   │   └── test_documents.py        # API endpoint tests
│   └── unit/
│       └── test_document_parser.py  # Document parser unit tests
│
├── 🚀 scripts/
│   ├── run_api.py                   # Start Flask API server
│   ├── run_ui.py                    # Start Streamlit UI
│   └── reset_db.py                  # Reset all data (development use)
│
├── 📦 data/
│   ├── uploads/                     # Uploaded document files
│   ├── chroma_db/                   # ChromaDB persistent vector index
│   └── processed/                   # Document metadata JSON store
│
├── 📝 logs/                         # Application logs
│
└── 📚 docs/
    └── PROJECT_STRUCTURE.md         # Detailed structure documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- pip package manager
- An [OpenRouter](https://openrouter.ai) account and API key (free tier available)

### Step 1 — Clone or Download

```bash
# If using git
git clone https://github.com/yourname/ai-legal-doc-review.git
cd ai-legal-doc-review

# Or just unzip the downloaded archive
cd ai-legal-doc-review
```

### Step 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ If you have multiple Python versions, use `python -m pip install -r requirements.txt`

### Step 3 — Create the `.env` File

Run this command to create your environment file:

```bash
# Windows PowerShell
python -c "
with open('.env', 'w') as f:
    f.write('''LLM_PROVIDER=openrouter
OPENROUTER_API_KEY=your_openrouter_key_here
OPENROUTER_MODEL=openai/gpt-oss-20b:free
FLASK_ENV=development
FLASK_DEBUG=true
API_HOST=0.0.0.0
API_PORT=5000
SECRET_KEY=change-this-in-production
API_BASE_URL=http://localhost:5000
UPLOAD_FOLDER=data/uploads
CHROMA_DB_PATH=data/chroma_db
PROCESSED_FOLDER=data/processed
MAX_UPLOAD_SIZE_MB=50
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
''')
print('Done!')
"
```

Replace `your_openrouter_key_here` with your actual key from [openrouter.ai/keys](https://openrouter.ai/keys).

### Step 4 — Configure OpenRouter Privacy Settings

> This step is **required** to use free models on OpenRouter.

1. Go to [openrouter.ai/settings/privacy](https://openrouter.ai/settings/privacy)
2. Enable **"Enable free endpoints that may train on inputs"**
3. Enable **"Enable free endpoints that may publish prompts"**
4. Save settings

### Step 5 — Run the Application

Open **two separate terminals**:

**Terminal 1 — Start the Flask API:**
```bash
python scripts/run_api.py
```

Expected output:
```
=======================================================
  ⚖️  AI Legal Document Review API
  Running on http://0.0.0.0:5000
  Swagger Docs: http://localhost:5000/docs
  LLM Provider: OPENROUTER
=======================================================
```

**Terminal 2 — Start the Streamlit UI:**
```bash
python scripts/run_ui.py
```

### Step 6 — Open in Browser

| Service | URL |
|---------|-----|
| 🖥️ Web Interface | http://localhost:8501 |
| 📖 API Swagger Docs | http://localhost:5000/docs |

---

## ⚙️ Configuration

All configuration is managed through the `.env` file:

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `openrouter` | LLM provider: `openrouter`, `openai`, or `gemini` |
| `OPENROUTER_API_KEY` | — | Your OpenRouter API key |
| `OPENROUTER_MODEL` | `openai/gpt-oss-20b:free` | Model to use for analysis |
| `FLASK_ENV` | `development` | Flask environment |
| `API_PORT` | `5000` | Flask API port |
| `API_BASE_URL` | `http://localhost:5000` | URL the frontend uses to call the API |
| `UPLOAD_FOLDER` | `data/uploads` | Where uploaded files are stored |
| `CHROMA_DB_PATH` | `data/chroma_db` | ChromaDB vector store location |
| `MAX_UPLOAD_SIZE_MB` | `50` | Maximum upload file size |
| `CHUNK_SIZE` | `1000` | Document chunk size for indexing |
| `CHUNK_OVERLAP` | `200` | Overlap between chunks |

### Switching AI Models

Edit `OPENROUTER_MODEL` in `.env` to use a different model. Recommended options:

| Model | Quality | Cost |
|-------|---------|------|
| `openai/gpt-oss-20b:free` | ⭐⭐⭐⭐ | Free |
| `openai/gpt-oss-120b:free` | ⭐⭐⭐⭐⭐ | Free |
| `mistralai/mistral-7b-instruct:free` | ⭐⭐⭐ | Free |
| `openai/gpt-4o-mini` | ⭐⭐⭐⭐⭐ | Paid (cheap) |
| `anthropic/claude-3-haiku` | ⭐⭐⭐⭐⭐ | Paid |

### Using OpenAI Instead

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-openai-key
```

### Using Google Gemini Instead

```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your-gemini-key
```

---

## 📡 API Reference

Base URL: `http://localhost:5000/api/v1`

Interactive Swagger documentation available at: `http://localhost:5000/docs`

### Health

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health/` | Returns API status and LLM provider info |
| `GET` | `/health/ping` | Simple ping/pong check |

### Documents

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/documents/upload` | Upload a legal document (multipart/form-data, field: `file`) |
| `GET` | `/documents/` | List all uploaded documents with metadata |
| `GET` | `/documents/{doc_id}` | Get metadata for a specific document |
| `DELETE` | `/documents/{doc_id}` | Delete a document and its vector index |

### Review / Analysis

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/review/summarise/{doc_id}` | Generate executive summary |
| `GET` | `/review/risks/{doc_id}` | Run risk analysis |
| `GET` | `/review/clauses/{doc_id}` | Extract and classify all clauses |
| `GET` | `/review/obligations/{doc_id}` | Extract all obligations and deadlines |
| `POST` | `/review/qa/{doc_id}` | Ask a question — body: `{"question": "..."}` |
| `POST` | `/review/compare` | Compare two docs — body: `{"doc_id_a": "...", "doc_id_b": "..."}` |

### Example: Upload a Document

```bash
curl -X POST http://localhost:5000/api/v1/documents/upload \
  -F "file=@contract.pdf"
```

### Example: Ask a Question

```bash
curl -X POST http://localhost:5000/api/v1/review/qa/{doc_id} \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the payment terms?"}'
```

### Example Response — Risk Analysis

```json
{
  "doc_id": "abc-123",
  "risk_analysis": {
    "overall_risk_level": "High",
    "risk_score": 72,
    "risks": [
      {
        "id": "R001",
        "category": "Liability",
        "severity": "High",
        "title": "Uncapped Liability Clause",
        "description": "The agreement contains no liability cap...",
        "clause_reference": "Section 7.2",
        "recommendation": "Negotiate a liability cap of 12 months' fees"
      }
    ],
    "missing_clauses": ["Force Majeure", "Dispute Resolution"],
    "summary": "The document presents a high risk profile..."
  }
}
```

---

## 🖥️ Frontend Pages

| Page | Description |
|------|-------------|
| 🏛️ **Home** | Dashboard with API status, document count, feature overview and quick start guide |
| 📤 **Upload Document** | Drag & drop file upload with real-time indexing progress and metadata display |
| 📁 **My Documents** | Full document library with preview, stats, selection and deletion |
| 📋 **Summarise** | Executive summary with parties, dates, obligations and rights in structured cards |
| ❓ **Q&A** | Natural language Q&A with example questions, confidence indicators and source citations |
| ⚠️ **Risk Analysis** | Risk overview metrics, interactive Plotly charts, detailed risk cards with recommendations |
| 📌 **Clause Extractor** | Filterable clause list with standard/non-standard badges and negotiation notes |
| 📅 **Obligations** | Obligations table + detail view filterable by party, with breach consequences highlighted |
| 🔍 **Compare Docs** | Side-by-side comparison with similarity score, difference analysis and clause coverage |

---

## 📄 Supported File Formats

| Format | Extension | Parser Used |
|--------|-----------|-------------|
| PDF Documents | `.pdf` | pdfplumber |
| Word Documents | `.docx` | python-docx |
| Plain Text | `.txt` | Built-in |
| Excel Spreadsheets | `.xlsx` | openpyxl |
| PowerPoint | `.pptx` | python-pptx |

Maximum file size: **50 MB** (configurable in `.env`)

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     USER BROWSER                            │
│                  http://localhost:8501                       │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP
┌─────────────────────▼───────────────────────────────────────┐
│                  STREAMLIT FRONTEND                          │
│  app.py → pages/ → components/ → utils/api_client.py        │
└─────────────────────┬───────────────────────────────────────┘
                      │ REST API calls
┌─────────────────────▼───────────────────────────────────────┐
│                  FLASK REST API                              │
│           http://localhost:5000/api/v1                       │
│                                                              │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │  /health    │  │  /documents  │  │     /review       │  │
│  └─────────────┘  └──────┬───────┘  └────────┬──────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │                   │
              ┌─────────────▼──┐    ┌───────────▼──────────┐
              │ Document       │    │  Review Service       │
              │ Service        │    │                       │
              │ - Parse        │    │  - Summarise          │
              │ - Chunk        │    │  - Risk Analysis      │
              │ - Index        │    │  - Clause Extract     │
              └───────┬────────┘    │  - Obligations        │
                      │             │  - Q&A                │
              ┌───────▼────────┐    │  - Compare            │
              │  ChromaDB      │    └───────────┬───────────┘
              │  Vector Store  │◄───────────────┘
              │                │    (semantic search)
              └────────────────┘
                                    ┌───────────────────────┐
                                    │  OpenRouter AI API    │
                                    │  (LLM calls)          │
                                    │  model: gpt-oss-20b   │
                                    └───────────────────────┘
```

### How Document Ingestion Works

```
Upload File
    │
    ▼
Document Parser          ← pdfplumber / python-docx / etc.
    │ (extract text)
    ▼
Text Chunker             ← splits into 1000-char chunks
    │                       with 200-char overlap
    ▼
ChromaDB Indexer         ← stores chunks as vectors
    │                       for semantic search
    ▼
Metadata Store           ← saves doc info to JSON
    │
    ▼
Ready for Analysis ✅
```

### How AI Analysis Works

```
User Request (e.g. Risk Analysis)
    │
    ▼
Review Service
    │
    ├── Get full document text
    │   (re-parse original file)
    │
    ├── Truncate to 12,000 chars
    │   (fits in LLM context)
    │
    ├── Fill prompt template
    │   (legal-specific prompt)
    │
    ├── Call OpenRouter API
    │   (LLM generates JSON)
    │
    └── Parse & return JSON response
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=backend --cov-report=html

# Run specific test file
pytest tests/api/test_documents.py -v

# Run unit tests only
pytest tests/unit/ -v
```

---

## 🔄 Resetting the Database

To clear all uploaded documents and the vector index:

```bash
python scripts/reset_db.py
```

> ⚠️ This permanently deletes all uploaded files and indexed data.

---

## 🗺️ Roadmap

| Feature | Status |
|---------|--------|
| PDF, DOCX, TXT, XLSX, PPTX parsing | ✅ Complete |
| Risk Analysis with scoring | ✅ Complete |
| Clause Extraction | ✅ Complete |
| Obligation Tracking | ✅ Complete |
| Natural Language Q&A | ✅ Complete |
| Document Comparison | ✅ Complete |
| Professional dark UI | ✅ Complete |
| Multi-LLM support (OpenRouter / OpenAI / Gemini) | ✅ Complete |
| User authentication & multi-user support | 🔜 Planned |
| PDF report export of analysis results | 🔜 Planned |
| Batch document processing | 🔜 Planned |
| Contract redlining & suggestions | 🔜 Planned |
| Deadline calendar integration | 🔜 Planned |
| Email alerts for obligation deadlines | 🔜 Planned |
| Cloud deployment (AWS / Azure) | 🔜 Planned |

---

## 📦 Dependencies

Key packages used in this project:

```
flask==3.0.3              # REST API framework
flask-restx==1.3.0        # Swagger auto-documentation
streamlit==1.37.1         # Web UI framework
chromadb==0.5.5           # Vector database
pdfplumber==0.11.3        # PDF text extraction
python-docx==1.1.2        # Word document parsing
plotly==5.23.0            # Interactive charts
requests==2.32.3          # HTTP client
python-dotenv==1.0.1      # Environment management
pytest==8.3.2             # Testing framework
```

Full dependency list in `requirements.txt`.

---

## ⚠️ Disclaimer

> LexAI is an AI-assisted tool designed to **support** legal document review, not replace qualified legal professionals. All analysis, summaries, risk assessments and Q&A responses are generated by AI and may contain errors or omissions.
>
> **Always consult a qualified solicitor or legal professional before making decisions based on any output from this tool.** The developers accept no liability for actions taken based on AI-generated analysis.

---

## 📄 License

This project is licensed under the MIT License.

---

## 🤝 Contact & Support

For questions, feature requests or support, please open an issue or reach out directly.

---

*Built with ⚖️ by the LexAI Team — Powered by OpenRouter AI + ChromaDB*
