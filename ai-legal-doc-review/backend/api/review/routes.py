"""
backend/api/review/routes.py
Review namespace — summarise, risks, clauses, QA, compare, obligations
"""
import logging
from flask import request
from flask_restx import Namespace, Resource

from backend.services.review_service import review_service

logger = logging.getLogger(__name__)
ns = Namespace("review", description="AI-driven legal document review")


# ── Summarise ─────────────────────────────────────────────────────────────

@ns.route("/summarise/<string:doc_id>")
@ns.param("doc_id", "Document ID")
class Summarise(Resource):
    def get(self, doc_id):
        """Generate an executive summary of the document."""
        try:
            result = review_service.summarise(doc_id)
            return {"doc_id": doc_id, "summary": result}, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"Summarise error: {e}")
            ns.abort(500, f"Analysis failed: {str(e)}")


# ── Risk Analysis ─────────────────────────────────────────────────────────

@ns.route("/risks/<string:doc_id>")
@ns.param("doc_id", "Document ID")
class RiskAnalysis(Resource):
    def get(self, doc_id):
        """Identify risks and red flags in the document."""
        try:
            result = review_service.analyse_risks(doc_id)
            return {"doc_id": doc_id, "risk_analysis": result}, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"Risk analysis error: {e}")
            ns.abort(500, f"Analysis failed: {str(e)}")


# ── Clause Extraction ─────────────────────────────────────────────────────

@ns.route("/clauses/<string:doc_id>")
@ns.param("doc_id", "Document ID")
class ClauseExtraction(Resource):
    def get(self, doc_id):
        """Extract and classify all legal clauses."""
        try:
            result = review_service.extract_clauses(doc_id)
            return {"doc_id": doc_id, "clauses": result}, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"Clause extraction error: {e}")
            ns.abort(500, f"Analysis failed: {str(e)}")


# ── Obligation Extraction ─────────────────────────────────────────────────

@ns.route("/obligations/<string:doc_id>")
@ns.param("doc_id", "Document ID")
class ObligationExtraction(Resource):
    def get(self, doc_id):
        """Extract all obligations and duties from the document."""
        try:
            result = review_service.extract_obligations(doc_id)
            return {"doc_id": doc_id, "obligations": result}, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"Obligation extraction error: {e}")
            ns.abort(500, f"Analysis failed: {str(e)}")


# ── Q&A ───────────────────────────────────────────────────────────────────

@ns.route("/qa/<string:doc_id>")
@ns.param("doc_id", "Document ID")
class QA(Resource):
    def post(self, doc_id):
        """Ask a question about the document.

        Body: { "question": "What is the payment term?" }
        """
        body = request.get_json()
        if not body or not body.get("question"):
            ns.abort(400, "Request body must contain 'question'")
        question = body["question"].strip()
        if not question:
            ns.abort(400, "'question' cannot be empty")
        try:
            result = review_service.answer_question(doc_id, question)
            return {"doc_id": doc_id, "question": question, "answer": result}, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"QA error: {e}")
            ns.abort(500, f"QA failed: {str(e)}")


# ── Document Comparison ────────────────────────────────────────────────────

@ns.route("/compare")
class Compare(Resource):
    def post(self):
        """Compare two documents.

        Body: { "doc_id_a": "...", "doc_id_b": "..." }
        """
        body = request.get_json()
        if not body or not body.get("doc_id_a") or not body.get("doc_id_b"):
            ns.abort(400, "Body must contain 'doc_id_a' and 'doc_id_b'")
        try:
            result = review_service.compare_documents(
                body["doc_id_a"], body["doc_id_b"]
            )
            return {
                "doc_id_a": body["doc_id_a"],
                "doc_id_b": body["doc_id_b"],
                "comparison": result,
            }, 200
        except ValueError as e:
            ns.abort(404, str(e))
        except Exception as e:
            logger.error(f"Compare error: {e}")
            ns.abort(500, f"Comparison failed: {str(e)}")
