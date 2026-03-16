"""
backend/services/review_service.py
Orchestrates all AI review tasks using LLM + vector store
"""
import json
import logging
import re
from typing import Dict, Any, Optional

from backend.core.llm_client import llm_client
from backend.core.vector_store import vector_store
from backend.services.document_service import document_service
from backend.utils.prompt_templates import prompts

logger = logging.getLogger(__name__)


class ReviewService:
    """AI-driven legal document review: summarise, risks, clauses, QA, compare."""

    # ── Summarisation ──────────────────────────────────────────────────────

    def summarise(self, doc_id: str) -> Dict[str, Any]:
        text = self._get_text_or_raise(doc_id)
        truncated = self._truncate(text, max_chars=12000)
        prompt = prompts.SUMMARISE.format(text=truncated)
        return self._generate_json(prompt)

    # ── Risk Analysis ──────────────────────────────────────────────────────

    def analyse_risks(self, doc_id: str) -> Dict[str, Any]:
        text = self._get_text_or_raise(doc_id)
        truncated = self._truncate(text, max_chars=12000)
        prompt = prompts.RISK_ANALYSIS.format(text=truncated)
        return self._generate_json(prompt)

    # ── Clause Extraction ──────────────────────────────────────────────────

    def extract_clauses(self, doc_id: str) -> Dict[str, Any]:
        text = self._get_text_or_raise(doc_id)
        truncated = self._truncate(text, max_chars=12000)
        prompt = prompts.CLAUSE_EXTRACTION.format(text=truncated)
        return self._generate_json(prompt)

    # ── Obligation Extraction ──────────────────────────────────────────────

    def extract_obligations(self, doc_id: str) -> Dict[str, Any]:
        text = self._get_text_or_raise(doc_id)
        truncated = self._truncate(text, max_chars=12000)
        prompt = prompts.OBLIGATIONS.format(text=truncated)
        return self._generate_json(prompt)

    # ── Q&A ───────────────────────────────────────────────────────────────

    def answer_question(self, doc_id: str, question: str) -> Dict[str, Any]:
        # Retrieve relevant chunks from vector store
        hits = vector_store.query(query_text=question, doc_id=doc_id, n_results=5)
        context = "\n\n---\n\n".join(h["text"] for h in hits)
        if not context:
            context = self._truncate(self._get_text_or_raise(doc_id), 8000)

        prompt = prompts.QA.format(context=context, question=question)
        return self._generate_json(prompt)

    # ── Document Comparison ────────────────────────────────────────────────

    def compare_documents(self, doc_id_a: str, doc_id_b: str) -> Dict[str, Any]:
        meta_a = document_service.get_document(doc_id_a)
        meta_b = document_service.get_document(doc_id_b)
        if not meta_a or not meta_b:
            raise ValueError("One or both documents not found")

        text_a = self._truncate(self._get_text_or_raise(doc_id_a), max_chars=6000)
        text_b = self._truncate(self._get_text_or_raise(doc_id_b), max_chars=6000)

        prompt = prompts.COMPARISON.format(
            doc_a_name=meta_a["filename"],
            text_a=text_a,
            doc_b_name=meta_b["filename"],
            text_b=text_b,
        )
        return self._generate_json(prompt)

    # ── Helpers ────────────────────────────────────────────────────────────

    def _get_text_or_raise(self, doc_id: str) -> str:
        text = document_service.get_document_text(doc_id)
        if not text:
            raise ValueError(f"Document '{doc_id}' not found or has no text")
        return text

    def _truncate(self, text: str, max_chars: int) -> str:
        if len(text) <= max_chars:
            return text
        return text[:max_chars] + "\n\n[... document truncated for analysis ...]"

    def _generate_json(self, prompt: str) -> Dict[str, Any]:
        """Call LLM and safely parse the JSON response."""
        try:
            raw = llm_client.generate(prompt, temperature=0.2, max_tokens=4096)
            return self._parse_json(raw)
        except Exception as e:
            logger.error(f"LLM generate/parse error: {e}")
            raise

    def _parse_json(self, raw: str) -> Dict[str, Any]:
        """Strip markdown fences and parse JSON."""
        # Remove ```json ... ``` or ``` ... ```
        cleaned = re.sub(r"```(?:json)?\s*", "", raw).strip().rstrip("```").strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            logger.error(f"JSON parse failed. Raw response:\n{cleaned[:500]}")
            # Return raw text wrapped so caller can still handle it
            return {"raw_response": cleaned, "parse_error": str(e)}


review_service = ReviewService()
