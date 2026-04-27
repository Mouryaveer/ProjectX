# Smart Legal Document Analyzer (AI Agent System)

Production-ready full-stack starter with FastAPI + React + LangGraph agents + classical algorithms.

## Features
- Upload PDF/DOCX/TXT and parse text
- AI workflow with 4 agents (LLM, Risk, Search, Recommendation)
- Manual implementations of Merge Sort, Binary Search, KMP/Brute Force, LCS, Huffman Coding
- APIs: `/upload`, `/analyze`, `/search`, `/compare`
- JWT auth
- SQL storage for documents/clauses/risk
- FAISS-backed semantic retrieval
- React + Tailwind dashboard with charts and comparison view

## Quick Start
```bash
cp backend/.env.example backend/.env
cd backend && pip install -r requirements.txt
uvicorn main:app --reload
```

```bash
cd frontend
npm install
npm run dev
```

## Demo Input
Use `backend/sample_data/sample_contract.txt`:
> The user must pay a penalty if the contract is terminated early.

Expected output:
- 🔴 Risk detected
- 📍 Clause location in section list
- 💡 Suggestion to review penalty terms

## Deployment
- Backend: Render (Dockerfile.backend)
- Frontend: Vercel (frontend static build) or Dockerfile.frontend
