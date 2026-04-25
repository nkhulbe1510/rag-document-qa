\# RAG Document Q\&A



A production-grade Retrieval-Augmented Generation (RAG) system that allows users to upload PDF documents and ask questions against them using natural language. 



\## Architecture 



PDF Upload → Chunking → Embeddings → Pinecone 

&#x20;↓

User Query → Hybrid Search (Vector + BM25 + RRF) → GPT-4o → Answer



\## Tech Stack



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



\## Features 



\- Upload any PDF and query it instantly 

\- Hybrid search combines semantic and keyword retrieval for better accuracy

\- Source citations shown with every answer

\- Structured JSON logging with request tracing

\- LangSmith integration for LLM observability 

\- Docker ready for deployment 



\## Project Structure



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



\## Setup



\### Backend 

```bash

cd backend

python -m venv venv 

venv\\Scripts\\activate# Windows

pip install -r requirements.txt

uvicorn app.main:app --reload



Frontend



cd frontend 

npm install

npm start



Environment Variables



Copy backend/.env.example to backend/.env and fill in:

OPENAI\_API\_KEY=

PINECONE\_API\_KEY= 

PINECONE\_INDEX\_NAME=

LANGCHAIN\_API\_KEY=

LANGCHAIN\_TRACING\_V2=true

LANGCHAIN\_PROJECT=

AWS\_ACCESS\_KEY\_ID=

AWS\_SECRET\_ACCESS\_KEY=

AWS\_BUCKET\_NAME=



Docker



docker-compose up --build 



How It Works



1\. Ingest — Upload a PDF → parsed into chunks → embedded via OpenAI → stored in Pinecone, BM25 index rebuilt in memory

2\. Query — User question → embedded → Vector search (Pinecone) + Keyword search (BM25) → RRF merges ranked lists → top chunks sent to GPT-4o → answer returned with sources

