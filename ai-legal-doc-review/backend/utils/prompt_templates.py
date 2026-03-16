"""
backend/utils/prompt_templates.py
All LLM prompts for legal document review tasks.
All prompts instruct the model to respond ONLY in valid JSON.
"""


class PromptTemplates:
    """Legal document review prompt library."""

    # ── 1. Summarisation ──────────────────────────────────────────────────

    SUMMARISE = """You are an expert legal analyst. Carefully read the following legal document text and produce a structured summary.

DOCUMENT TEXT:
{text}

Respond ONLY with valid JSON (no markdown fences) matching this schema:
{{
  "executive_summary": "2-3 sentence overview",
  "document_type": "e.g. Contract, NDA, Lease Agreement, Terms of Service",
  "parties_involved": ["Party A", "Party B"],
  "key_dates": [
    {{"label": "Effective Date", "date": "YYYY-MM-DD or as stated"}}
  ],
  "key_obligations": ["obligation 1", "obligation 2"],
  "key_rights": ["right 1", "right 2"],
  "governing_law": "jurisdiction or N/A",
  "term_duration": "duration or N/A",
  "word_count_estimate": 0
}}"""

    # ── 2. Risk Analysis ─────────────────────────────────────────────────

    RISK_ANALYSIS = """You are a senior legal risk analyst specialising in contract review. Analyse the following legal document for risks, red flags, and unfavourable clauses.

DOCUMENT TEXT:
{text}

Respond ONLY with valid JSON (no markdown fences):
{{
  "overall_risk_level": "Low | Medium | High | Critical",
  "risk_score": 0,
  "risks": [
    {{
      "id": "R001",
      "category": "e.g. Liability, Termination, IP, Confidentiality, Payment",
      "severity": "Low | Medium | High | Critical",
      "title": "Short title",
      "description": "Detailed description of the risk",
      "clause_reference": "Section X.X or quote snippet",
      "recommendation": "What should be done or negotiated"
    }}
  ],
  "missing_clauses": ["e.g. Dispute Resolution", "Force Majeure"],
  "summary": "Overall risk assessment paragraph"
}}"""

    # ── 3. Clause Extraction ──────────────────────────────────────────────

    CLAUSE_EXTRACTION = """You are an expert legal document analyst. Extract and classify all significant clauses from the following legal document.

DOCUMENT TEXT:
{text}

Respond ONLY with valid JSON (no markdown fences):
{{
  "clauses": [
    {{
      "id": "C001",
      "type": "e.g. Confidentiality, Termination, Liability, Payment, IP Assignment, Non-Compete, Indemnification, Dispute Resolution, Governing Law, Force Majeure",
      "title": "Clause title",
      "text": "Verbatim or close paraphrase of the clause text",
      "page_reference": "Page X or N/A",
      "significance": "Why this clause matters",
      "is_standard": true,
      "negotiation_notes": "Notes for negotiation if non-standard"
    }}
  ],
  "clause_count": 0,
  "missing_standard_clauses": ["list of commonly expected but absent clauses"]
}}"""

    # ── 4. Q&A ────────────────────────────────────────────────────────────

    QA = """You are an expert legal assistant. Use the following legal document context to answer the user's question accurately and clearly.

DOCUMENT CONTEXT (most relevant sections):
{context}

USER QUESTION: {question}

Respond ONLY with valid JSON (no markdown fences):
{{
  "answer": "Clear, direct answer to the question",
  "confidence": "High | Medium | Low",
  "source_references": ["Direct quote or section reference that supports the answer"],
  "caveats": "Any limitations, ambiguities, or recommended professional legal advice",
  "related_topics": ["other relevant aspects the user may want to explore"]
}}"""

    # ── 5. Document Comparison ────────────────────────────────────────────

    COMPARISON = """You are a senior legal analyst. Compare the two legal documents below and highlight key differences, similarities, and recommendations.

DOCUMENT A ({doc_a_name}):
{text_a}

DOCUMENT B ({doc_b_name}):
{text_b}

Respond ONLY with valid JSON (no markdown fences):
{{
  "similarity_score": 0,
  "summary": "High-level comparison summary",
  "key_differences": [
    {{
      "category": "e.g. Payment Terms, Liability Cap, Termination",
      "doc_a": "How it appears in Document A",
      "doc_b": "How it appears in Document B",
      "significance": "Low | Medium | High",
      "notes": "Which version is more favourable and why"
    }}
  ],
  "clauses_only_in_a": ["clause types present in A but absent in B"],
  "clauses_only_in_b": ["clause types present in B but absent in A"],
  "shared_clauses": ["clause types present in both"],
  "recommendation": "Which document is more favourable overall and why"
}}"""

    # ── 6. Obligation Extraction ──────────────────────────────────────────

    OBLIGATIONS = """You are a legal expert. Extract all obligations, duties, and deadlines from the following legal document. Distinguish between obligations of each party.

DOCUMENT TEXT:
{text}

Respond ONLY with valid JSON (no markdown fences):
{{
  "obligations": [
    {{
      "id": "O001",
      "party": "Name of obligated party",
      "obligation": "Clear description of what they must do",
      "deadline": "Date, timeframe, or 'Ongoing' or 'N/A'",
      "condition": "Triggering condition if any",
      "consequence_of_breach": "What happens if not fulfilled",
      "clause_reference": "Section X.X"
    }}
  ],
  "total_count": 0,
  "high_priority_count": 0
}}"""


prompts = PromptTemplates()
