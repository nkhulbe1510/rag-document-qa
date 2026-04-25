# RAG Document Q&A — Frontend                                                                                                                                                                                                                     
                                                                                                                                                                                                                                                  
React frontend for the RAG Document Q&A system.                                                                                                                                                                                                   
   
## Features                                                                                                                                                                                                                                       
- Upload PDF documents                                                                                                                                                                                                                          
- Ask questions against uploaded documents
- View answers with source citations

## Setup
bash
npm install
npm start

Tech Stack

- React
- Axios
- react-markdown                                                                                                                                                                                                                                  
   
And also update the **root level** — create a `README.md` at `C:\Users\nishakhulbe\rag-document-qa\README.md`:                                                                                                                                    
                                                                                                                                                                                                                                                    
markdown
# RAG Document Q&A                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                  
A production-grade RAG (Retrieval-Augmented Generation) system for document Q&A.                                                                                                                                                                  
   
## Stack                                                                                                                                                                                                                                          
- Backend: FastAPI + Python                                                                                                                                                                                                                     
- LLM: GPT-4o
- Embeddings: OpenAI text-embedding-3-small                                                                                                                                                                                                       
- Vector DB: Pinecone
- Retrieval: Hybrid Search (Vector + BM25 + RRF)                                                                                                                                                                                                  
- Frontend: React                                                                                                                                                                                                                                 
- Deployment: AWS ECS Fargate (configured)                                                                                                                                                                                                        
- Observability: LangSmith + structlog                                                                                                                                                                                                            
                                                                                                                                                                                                                                                  
 ##
 Setup                                                                                                                                                                                                                                          
See backend/ and frontend/ folders for individual setup instructions.