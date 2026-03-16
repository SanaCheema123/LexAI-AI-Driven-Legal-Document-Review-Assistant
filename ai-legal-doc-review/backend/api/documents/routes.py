"""
backend/api/documents/routes.py
Documents namespace — upload, list, get, delete
"""
import os
import logging
from pathlib import Path
from werkzeug.utils import secure_filename
from flask import request
from flask_restx import Namespace, Resource, fields

from config.settings import settings
from backend.services.document_service import document_service

logger = logging.getLogger(__name__)
ns = Namespace("documents", description="Legal document management")

# ── Response models ───────────────────────────────────────────────────────

doc_meta_model = ns.model("DocumentMeta", {
    "doc_id": fields.String,
    "filename": fields.String,
    "extension": fields.String,
    "page_count": fields.Integer,
    "word_count": fields.Integer,
    "chunk_count": fields.Integer,
    "uploaded_at": fields.String,
    "status": fields.String,
    "text_preview": fields.String,
})


def _allowed_file(filename: str) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in settings.ALLOWED_EXTENSIONS
    )


# ── Endpoints ─────────────────────────────────────────────────────────────

@ns.route("/upload")
class DocumentUpload(Resource):
    def post(self):
        """Upload a legal document (PDF, DOCX, TXT, XLSX, PPTX)."""
        if "file" not in request.files:
            ns.abort(400, "No file part in the request")

        file = request.files["file"]
        if file.filename == "":
            ns.abort(400, "No file selected")

        if not _allowed_file(file.filename):
            ns.abort(
                400,
                f"Unsupported file type. Allowed: {', '.join(settings.ALLOWED_EXTENSIONS)}",
            )

        filename = secure_filename(file.filename)
        save_path = settings.UPLOAD_FOLDER / filename
        file.save(str(save_path))

        try:
            meta = document_service.ingest_document(save_path, filename)
            return {"message": "Document uploaded and indexed", "document": meta}, 201
        except Exception as e:
            logger.error(f"Ingest error: {e}")
            ns.abort(500, f"Failed to process document: {str(e)}")


@ns.route("/")
class DocumentList(Resource):
    def get(self):
        """List all uploaded documents."""
        docs = document_service.list_documents()
        return {"documents": docs, "count": len(docs)}, 200


@ns.route("/<string:doc_id>")
@ns.param("doc_id", "Document identifier")
class DocumentDetail(Resource):
    def get(self, doc_id):
        """Get metadata for a specific document."""
        doc = document_service.get_document(doc_id)
        if not doc:
            ns.abort(404, f"Document '{doc_id}' not found")
        return doc, 200

    def delete(self, doc_id):
        """Delete a document and its index."""
        deleted = document_service.delete_document(doc_id)
        if not deleted:
            ns.abort(404, f"Document '{doc_id}' not found")
        return {"message": f"Document '{doc_id}' deleted"}, 200
