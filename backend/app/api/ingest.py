from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.ingestion import process_pdf
from app.core.embedder import embed_chunks
from app.core.vector_data import upsert_chunks
from app.core.dataRetrieval import update_bm25_index
from app.core.logger import logger
from app.models.schemas import IngestResponse
import boto3
from app.config import settings
import time

router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
async def ingest_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    start = time.time()
    file_bytes = await file.read()

    # store original PDF in S3 for re-embedding later
    try:
        s3.put_object(
            Bucket=settings.aws_bucket_name,
            Key=f"documents/{file.filename}",
            Body=file_bytes
        )
        logger.info("pdf_uploaded_to_s3",filename=file.filename)
    except Exception as e:
          #have put catch because aws is not running in my local so this tep will fail
          logger.info("s3_upload_skipped", reason=str(e))

    chunks = process_pdf(file_bytes, file.filename)
    if not chunks:
        raise HTTPException(status_code=400, detail="Could not extract text from PDF")

    chunks_with_embeddings = embed_chunks(chunks)
    count = upsert_chunks(chunks_with_embeddings)

    # update BM25 index with new chunks
    update_bm25_index(chunks)

    logger.info(
        "document_ingested",
        filename=file.filename,
        chunks_stored=count,
        total_ms=round((time.time() - start) * 1000)
    )

    return IngestResponse(
        filename=file.filename,
        chunks_stored=count,
        message=f"Successfully ingested {file.filename} into {count} chunks",
    )