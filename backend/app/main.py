from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import ingest,query

app = FastAPI(title="RAG Document Q&A", version="1.0.0")

app.add_middleware(
	CORSMiddleware,
	allow_origins={"*"},
	allow_credentials=False,
	allow_methods={"*"},
	allow_headers={"*"},
)

app.include_router(ingest.router, prefix="/api/v1")
app.include_router(query.router, prefix="/api/v1")

@app.get("/health")
def health():
	return {"status": "ok"}