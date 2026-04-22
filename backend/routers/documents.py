from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from agents.workflow import AgentOrchestrator
from algorithms.huffman import huffman_encode
from algorithms.lcs import lcs_length
from algorithms.merge_sort import merge_sort
from algorithms.string_matching import kmp_search
from models.db import get_db
from models.entities import Clause, Document, User
from models.schemas import AnalyzeRequest, AnalyzeResponse, ClauseOut, CompareRequest, CompareResponse, SearchRequest, SearchResponse
from services.auth_service import get_current_user
from services.document_service import extract_text, split_clauses, validate_file
from services.vector_service import vector_store

router = APIRouter(tags=["documents"])
orchestrator = AgentOrchestrator()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    validate_file(file.filename)
    text = await extract_text(file)
    if not text.strip():
        raise HTTPException(status_code=400, detail="Empty document")

    encoded, _ = huffman_encode(text)
    doc = Document(owner_id=user.id, filename=file.filename, raw_text=text, compressed_text=encoded)
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return {"document_id": doc.id, "filename": doc.filename}


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_document(payload: AnalyzeRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    doc = db.query(Document).filter(Document.id == payload.document_id, Document.owner_id == user.id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    clauses_raw = split_clauses(doc.raw_text)
    clause_dicts = [
        {
            "section_index": i + 1,
            "text": clause,
            "clause_type": "General",
            "risk_level": "Low",
            "risk_score": 0.0,
            "importance_score": 0.2,
        }
        for i, clause in enumerate(clauses_raw)
    ]
    state = orchestrator.run(clause_dicts)
    sorted_clauses = merge_sort(state["clauses"])

    db.query(Clause).filter(Clause.document_id == doc.id).delete()
    for item in sorted_clauses:
        db.add(
            Clause(
                document_id=doc.id,
                section_index=item["section_index"],
                text=item["text"],
                clause_type=item.get("clause_type", "General"),
                risk_level=item["risk_level"],
                risk_score=item["risk_score"],
                importance_score=item["importance_score"],
            )
        )
    doc.summary = state["summary"]
    db.commit()

    vector_store.add([{"document_id": doc.id, "section_index": c["section_index"], "text": c["text"]} for c in sorted_clauses])

    return AnalyzeResponse(
        document_id=doc.id,
        summary=state["summary"],
        risk_score=state["risk_score"],
        recommendations=state["recommendations"],
        clauses=[ClauseOut(**c) for c in sorted_clauses],
    )


@router.post("/search", response_model=SearchResponse)
async def search_clauses(payload: SearchRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    doc = db.query(Document).filter(Document.id == payload.document_id, Document.owner_id == user.id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    clauses = db.query(Clause).filter(Clause.document_id == doc.id).all()
    filtered = [c for c in clauses if payload.query.lower() in c.text.lower()]

    keywords = ["penalty", "fine", "liability", "termination", payload.query.lower()]
    hits = {}
    for kw in keywords:
        idxs = [c.section_index for c in clauses if kmp_search(c.text, kw)]
        if idxs:
            hits[kw] = idxs

    semantic = vector_store.search(payload.query)
    for item in semantic:
        if item["section_index"] not in [f.section_index for f in filtered]:
            maybe = next((c for c in clauses if c.section_index == item["section_index"]), None)
            if maybe:
                filtered.append(maybe)

    return SearchResponse(
        matches=[
            ClauseOut(
                section_index=f.section_index,
                text=f.text,
                clause_type=f.clause_type,
                risk_level=f.risk_level,
                risk_score=f.risk_score,
                importance_score=f.importance_score,
            )
            for f in filtered
        ],
        keyword_hits=hits,
    )


@router.post("/compare", response_model=CompareResponse)
async def compare_document(payload: CompareRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    doc = db.query(Document).filter(Document.id == payload.document_id, Document.owner_id == user.id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    lcs = lcs_length(doc.raw_text.lower(), payload.template_text.lower())
    ratio = lcs / max(len(doc.raw_text), len(payload.template_text), 1)

    template_terms = {t.strip('.,').lower() for t in payload.template_text.split() if len(t) > 5}
    source_terms = {t.strip('.,').lower() for t in doc.raw_text.split()}
    missing = sorted(list(template_terms - source_terms))[:20]

    return CompareResponse(lcs_length=lcs, similarity_ratio=round(ratio, 3), missing_terms=missing)
