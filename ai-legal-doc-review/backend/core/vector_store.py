"""
backend/core/vector_store.py
ChromaDB wrapper for document chunk storage and semantic retrieval
"""
import logging
import uuid
from typing import List, Dict, Any, Optional

from config.settings import settings

logger = logging.getLogger(__name__)


class VectorStore:
    """Manages a ChromaDB collection for legal document chunks."""

    COLLECTION_NAME = "legal_documents"

    def __init__(self):
        self._client = None
        self._collection = None
        self._init()

    def _init(self):
        try:
            import chromadb
            from chromadb.config import Settings as ChromaSettings

            self._client = chromadb.PersistentClient(
                path=str(settings.CHROMA_DB_PATH),
                settings=ChromaSettings(anonymized_telemetry=False),
            )
            self._collection = self._client.get_or_create_collection(
                name=self.COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"},
            )
            logger.info(f"ChromaDB ready — collection '{self.COLLECTION_NAME}'")
        except Exception as e:
            logger.error(f"ChromaDB init error: {e}")
            raise

    # ── Write ──────────────────────────────────────────────────────────────

    def add_document(
        self,
        doc_id: str,
        chunks: List[str],
        metadata: Dict[str, Any],
    ) -> int:
        """Index document chunks. Returns number of chunks added."""
        if not chunks:
            return 0

        ids = [f"{doc_id}_chunk_{i}" for i in range(len(chunks))]
        metadatas = [{**metadata, "doc_id": doc_id, "chunk_index": i} for i in range(len(chunks))]

        self._collection.add(
            ids=ids,
            documents=chunks,
            metadatas=metadatas,
        )
        logger.info(f"Indexed {len(chunks)} chunks for doc '{doc_id}'")
        return len(chunks)

    def delete_document(self, doc_id: str):
        """Remove all chunks belonging to doc_id."""
        self._collection.delete(where={"doc_id": doc_id})
        logger.info(f"Deleted chunks for doc '{doc_id}'")

    # ── Query ──────────────────────────────────────────────────────────────

    def query(
        self,
        query_text: str,
        doc_id: Optional[str] = None,
        n_results: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Semantic search over stored chunks.

        Returns list of dicts with keys: text, metadata, distance.
        """
        where = {"doc_id": doc_id} if doc_id else None

        results = self._collection.query(
            query_texts=[query_text],
            n_results=min(n_results, self._collection.count() or 1),
            where=where,
            include=["documents", "metadatas", "distances"],
        )

        hits = []
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            hits.append({"text": doc, "metadata": meta, "distance": dist})

        return hits

    def list_documents(self) -> List[str]:
        """Return unique doc_ids stored in the collection."""
        if self._collection.count() == 0:
            return []
        results = self._collection.get(include=["metadatas"])
        seen = set()
        for meta in results["metadatas"]:
            seen.add(meta.get("doc_id", ""))
        return [d for d in seen if d]

    def document_exists(self, doc_id: str) -> bool:
        results = self._collection.get(where={"doc_id": doc_id}, limit=1)
        return len(results["ids"]) > 0

    def get_chunk_count(self, doc_id: Optional[str] = None) -> int:
        if doc_id:
            results = self._collection.get(where={"doc_id": doc_id})
            return len(results["ids"])
        return self._collection.count()

    def reset(self):
        """Drop and recreate the collection (dev/test use)."""
        self._client.delete_collection(self.COLLECTION_NAME)
        self._collection = self._client.get_or_create_collection(self.COLLECTION_NAME)
        logger.warning("Vector store reset — all data deleted")


vector_store = VectorStore()
