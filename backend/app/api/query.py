from fastapi import APIRouter, HTTPException
from app.core.dataRetrieval import retrieve
from app.core.generator import generate_answer 
from app.core.embedder import embed_single_text    
from app.core.cache import get_cached_response, set_cached_response                                                                                                                                                                                               
from app.models.schemas import QueryRequest, QueryResponse, SourceModel
from app.core.logger import logger
import time
                                                                                                                                                                                                                                                    
router = APIRouter()                                                                                                                                                                                                                            


@router.post("/query", response_model=QueryResponse)
async def query_document(request: QueryRequest):
    if not request.question.strip():                                                                                                                                                                                                              
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    start = time.time()
                                                                                                                                                                                                                                                    
    # check semantic cache first
    #commenting as redis is not getting connected in my local.
    #query_embedding = embed_single_text(request.question)
    #cached = get_cached_response(query_embedding)

    #if cached:
       # logger.info("serving_from_cache", question=request.question)
        #return QueryResponse(
         #   answer=cached["answer"],
          #  sources=[SourceModel(**s) for s in cached["sources"]],
           # tokens_used=cached["tokens_used"]
        #)

    # cache miss — run full pipeline
    retrieval_start = time.time()
    chunks = retrieve(request.question, top_k=request.top_k)
    retrieval_ms = round((time.time() - retrieval_start) * 1000)

    if not chunks:
        raise HTTPException(status_code=404, detail="No relevant chunks found")

    llm_start = time.time()
    result = generate_answer(request.question, chunks)
    llm_ms = round((time.time() - llm_start) * 1000)

    logger.info(
        "query_processed",
        question=request.question,
        chunks_retrieved=len(chunks),
        tokens_used=result["tokens_used"],
        retrieval_ms=retrieval_ms,
        llm_ms=llm_ms,
        total_ms=round((time.time() - start) * 1000),
        top_score=round(chunks[0].get("score", 0), 4) if chunks else 0
    )

    # store in cache
    #set_cached_response(query_embedding, {
       # "answer": result["answer"],
       # "sources": result["sources"],
       # "tokens_used": result["tokens_used"]
    #})

    return QueryResponse(
        answer=result["answer"],
        sources=[SourceModel(**source) for source in result["sources"]],
        tokens_used=result["tokens_used"]
    )