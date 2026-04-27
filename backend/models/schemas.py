from pydantic import BaseModel


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserIn(BaseModel):
    username: str
    password: str


class SearchRequest(BaseModel):
    document_id: int
    query: str


class CompareRequest(BaseModel):
    document_id: int
    template_text: str


class AnalyzeRequest(BaseModel):
    document_id: int


class ClauseOut(BaseModel):
    section_index: int
    text: str
    clause_type: str
    risk_level: str
    risk_score: float
    importance_score: float


class AnalyzeResponse(BaseModel):
    document_id: int
    summary: str
    risk_score: float
    clauses: list[ClauseOut]
    recommendations: list[str]


class SearchResponse(BaseModel):
    matches: list[ClauseOut]
    keyword_hits: dict[str, list[int]]


class CompareResponse(BaseModel):
    lcs_length: int
    similarity_ratio: float
    missing_terms: list[str]
