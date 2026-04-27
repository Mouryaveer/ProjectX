from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from models.db import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(64), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    raw_text = Column(Text, nullable=False)
    summary = Column(Text, default="")
    compressed_text = Column(Text, default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    clauses = relationship("Clause", back_populates="document", cascade="all, delete-orphan")


class Clause(Base):
    __tablename__ = "clauses"
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    section_index = Column(Integer, nullable=False)
    text = Column(Text, nullable=False)
    clause_type = Column(String(32), default="General")
    risk_level = Column(String(16), default="Low")
    risk_score = Column(Float, default=0.0)
    importance_score = Column(Float, default=0.0)

    document = relationship("Document", back_populates="clauses")
