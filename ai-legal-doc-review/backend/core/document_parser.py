"""
backend/core/document_parser.py
Parses PDF, DOCX, TXT, XLSX, PPTX → plain text + metadata
"""
import logging
from pathlib import Path
from typing import Dict, Any

logger = logging.getLogger(__name__)


class DocumentParser:
    """Extracts raw text and metadata from multiple legal document formats."""

    PARSERS = {
        ".pdf": "_parse_pdf",
        ".docx": "_parse_docx",
        ".txt": "_parse_txt",
        ".xlsx": "_parse_xlsx",
        ".pptx": "_parse_pptx",
    }

    def parse(self, file_path: str | Path) -> Dict[str, Any]:
        """
        Parse a document file and return text + metadata.

        Returns:
            {
                "text": str,
                "metadata": {
                    "filename": str,
                    "extension": str,
                    "page_count": int,
                    "word_count": int,
                    "char_count": int,
                }
            }
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        ext = path.suffix.lower()
        parser_method = self.PARSERS.get(ext)
        if not parser_method:
            raise ValueError(f"Unsupported file type: {ext}")

        logger.info(f"Parsing {path.name} ({ext})")
        text, page_count = getattr(self, parser_method)(path)

        return {
            "text": text,
            "metadata": {
                "filename": path.name,
                "extension": ext,
                "page_count": page_count,
                "word_count": len(text.split()),
                "char_count": len(text),
            },
        }

    # ── Private parsers ────────────────────────────────────────────────────

    def _parse_pdf(self, path: Path):
        try:
            import pdfplumber
            pages = []
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text() or ""
                    pages.append(page_text)
            return "\n\n".join(pages), len(pages)
        except Exception as e:
            logger.error(f"PDF parse error: {e}")
            raise

    def _parse_docx(self, path: Path):
        try:
            from docx import Document
            doc = Document(path)
            paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
            # Also extract table text
            for table in doc.tables:
                for row in table.rows:
                    row_text = " | ".join(cell.text.strip() for cell in row.cells)
                    if row_text.strip():
                        paragraphs.append(row_text)
            return "\n\n".join(paragraphs), len(doc.paragraphs)
        except Exception as e:
            logger.error(f"DOCX parse error: {e}")
            raise

    def _parse_txt(self, path: Path):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            lines = text.splitlines()
            return text, len(lines)
        except Exception as e:
            logger.error(f"TXT parse error: {e}")
            raise

    def _parse_xlsx(self, path: Path):
        try:
            import openpyxl
            wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
            sheets_text = []
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                rows = []
                for row in ws.iter_rows(values_only=True):
                    row_text = " | ".join(str(c) for c in row if c is not None)
                    if row_text.strip():
                        rows.append(row_text)
                sheets_text.append(f"[Sheet: {sheet_name}]\n" + "\n".join(rows))
            return "\n\n".join(sheets_text), len(wb.sheetnames)
        except Exception as e:
            logger.error(f"XLSX parse error: {e}")
            raise

    def _parse_pptx(self, path: Path):
        try:
            from pptx import Presentation
            prs = Presentation(path)
            slides_text = []
            for i, slide in enumerate(prs.slides, 1):
                slide_texts = []
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        slide_texts.append(shape.text.strip())
                slides_text.append(f"[Slide {i}]\n" + "\n".join(slide_texts))
            return "\n\n".join(slides_text), len(prs.slides)
        except Exception as e:
            logger.error(f"PPTX parse error: {e}")
            raise


document_parser = DocumentParser()
