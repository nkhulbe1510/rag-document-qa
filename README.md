# RAG Document Q\&A
A production-grade Retrieval-Augmented Generation (RAG) system that allows users to upload PDF documents and ask questions against them using natural language. 

## Architecture 
PDF Upload → Chunking → Embeddings → Pinecone 
                                        ↓
User Query → Hybrid Search (Vector + BM25 + RRF) → GPT-4o → Answer


## Tech Stack
| Layer | Technology |
|---|---|
| Backend | Python 3.13, FastAPI, Uvicorn | 
| LLM | OpenAI GPT-4o | 
| Embeddings | text-embedding-3-small (1536 dims) |
| Vector DB | Pinecone |
| Retrieval | Hybrid Search — Vector + BM25 + RRF |
| PDF Parsing | pypdf + LangChain RecursiveCharacterTextSplitter |
| Frontend | React, Axios, react-markdown | 
| Observability | LangSmith, structlog |
| Deployment | AWS ECS Fargate + S3 (configured) |


## Features 
- Upload any PDF and query it instantly 
- Hybrid search combines semantic and keyword retrieval for better accuracy
- Source citations shown with every answer
- Structured JSON logging with request tracing
- LangSmith integration for LLM observability 
- Docker ready for deployment 


## Project Structure
rag-document-qa/
├── backend/
│ ├── app/
│ │ ├── api/# FastAPI routes (/ingest, /query)
│ │ ├── core/ # Ingestion, embedder, retriever, generator 
│ │ └── models/ # Pydantic schemas
│ ├── Dockerfile
│ └── requirements.txt
├── frontend/ 
│ └── src/
│ └── components/ # UploadPanel, ChatPanel, SourceCard
├── infra/
│ └── terraform/# AWS ECS + S3 infrastructure 
├── .github/
│ └── workflows/# CI/CD pipeline
└── docker-compose.yml


## Setup


### Backend 
```bash
cd backend
python -m venv venv 
venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload


Frontend:

cd frontend
npm install
npm start



Environment Variables:
Copy backend/.env.example to backend/.env and fill in:

OPENAI_API_KEY=
PINECONE_API_KEY= 
PINECONE_INDEX_NAME=
LANGCHAIN_API_KEY=
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_BUCKET_NAME=



Docker:
docker-compose up --build 


How It Works:
1. Ingest — Upload a PDF → parsed into chunks → embedded via OpenAI → stored in Pinecone, BM25 index rebuilt in memory

2. Query — User question → embedded → Vector search (Pinecone) + Keyword search (BM25) → RRF merges ranked lists → top chunks sent to GPT-4o → answer returned with sources

