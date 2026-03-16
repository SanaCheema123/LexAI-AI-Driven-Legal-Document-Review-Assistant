"""
backend/services/document_service.py
Handles document ingestion: parse → chunk → index → persist metadata
"""
import json
import logging
import uuid
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional

from config.settings import settings
from backend.core.document_parser import document_parser
from backend.core.vector_store import vector_store

logger = logging.getLogger(__name__)

# Simple file-based metadata store (swap for a DB in production)
METADATA_FILE = settings.PROCESSED_FOLDER / "documents_metadata.json"


class DocumentService:
    """Manages the full lifecycle of a legal document."""

    def __init__(self):
        self._metadata: Dict[str, Dict] = self._load_metadata()

    # ── Ingest ─────────────────────────────────────────────────────────────

    def ingest_document(self, file_path: str | Path, original_filename: str) -> Dict[str, Any]:
        """
        Full ingestion pipeline:
          1. Parse text
          2. Chunk text
          3. Store chunks in vector store
          4. Save metadata

        Returns document metadata dict.
        """
        file_path = Path(file_path)
        doc_id = str(uuid.uuid4())

        logger.info(f"Ingesting '{original_filename}' as doc_id={doc_id}")

        # 1. Parse
        parsed = document_parser.parse(file_path)
        text = parsed["text"]
        file_metadata = parsed["metadata"]

        # 2. Chunk
        chunks = self._chunk_text(text)

        # 3. Index
        chunk_count = vector_store.add_document(
            doc_id=doc_id,
            chunks=chunks,
            metadata={
                "filename": original_filename,
                "file_path": str(file_path),
                "extension": file_metadata["extension"],
            },
        )

        # 4. Save metadata
        doc_meta = {
            "doc_id": doc_id,
            "filename": original_filename,
            "file_path": str(file_path),
            "extension": file_metadata["extension"],
            "page_count": file_metadata["page_count"],
            "word_count": file_metadata["word_count"],
            "char_count": file_metadata["char_count"],
            "chunk_count": chunk_count,
            "uploaded_at": datetime.utcnow().isoformat(),
            "status": "ready",
            "text_preview": text[:500] + "..." if len(text) > 500 else text,
        }
        self._metadata[doc_id] = doc_meta
        self._save_metadata()

        logger.info(f"Ingestion complete: {chunk_count} chunks indexed")
        return doc_meta

    # ── Read ───────────────────────────────────────────────────────────────

    def get_document(self, doc_id: str) -> Optional[Dict[str, Any]]:
        return self._metadata.get(doc_id)

    def list_documents(self) -> List[Dict[str, Any]]:
        return list(self._metadata.values())

    def get_document_text(self, doc_id: str) -> Optional[str]:
        """Re-parse the original file to get full text."""
        meta = self._metadata.get(doc_id)
        if not meta:
            return None
        try:
            parsed = document_parser.parse(meta["file_path"])
            return parsed["text"]
        except Exception as e:
            logger.error(f"Error reading text for doc {doc_id}: {e}")
            return None

    # ── Delete ─────────────────────────────────────────────────────────────

    def delete_document(self, doc_id: str) -> bool:
        if doc_id not in self._metadata:
            return False
        meta = self._metadata.pop(doc_id)
        vector_store.delete_document(doc_id)
        # Optionally remove the uploaded file
        try:
            Path(meta["file_path"]).unlink(missing_ok=True)
        except Exception:
            pass
        self._save_metadata()
        logger.info(f"Deleted document {doc_id}")
        return True

    # ── Helpers ────────────────────────────────────────────────────────────

    def _chunk_text(self, text: str) -> List[str]:
        """Split text into overlapping chunks."""
        size = settings.CHUNK_SIZE
        overlap = settings.CHUNK_OVERLAP
        chunks = []
        start = 0
        while start < len(text):
            end = start + size
            chunks.append(text[start:end])
            start += size - overlap
        return [c.strip() for c in chunks if c.strip()]

    def _load_metadata(self) -> Dict[str, Dict]:
        if METADATA_FILE.exists():
            try:
                return json.loads(METADATA_FILE.read_text())
            except Exception:
                return {}
        return {}

    def _save_metadata(self):
        METADATA_FILE.write_text(json.dumps(self._metadata, indent=2))


document_service = DocumentService()
