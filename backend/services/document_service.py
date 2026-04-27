from io import BytesIO
from pathlib import Path

import docx
import PyPDF2
from fastapi import HTTPException, UploadFile

SUPPORTED_TYPES = {".pdf", ".docx", ".txt"}


def validate_file(filename: str) -> None:
    ext = Path(filename).suffix.lower()
    if ext not in SUPPORTED_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")


async def extract_text(file: UploadFile) -> str:
    content = await file.read()
    ext = Path(file.filename).suffix.lower()

    if ext == ".txt":
        return content.decode("utf-8", errors="ignore")

    if ext == ".pdf":
        reader = PyPDF2.PdfReader(BytesIO(content))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return text

    if ext == ".docx":
        document = docx.Document(BytesIO(content))
        return "\n".join(p.text for p in document.paragraphs)

    raise HTTPException(status_code=400, detail="Could not parse file")


def split_clauses(text: str) -> list[str]:
    chunks = [c.strip() for c in text.replace("\r", "").split("\n") if c.strip()]
    return chunks
