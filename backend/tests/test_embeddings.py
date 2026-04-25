import sys  
sys.path.append(".")

from app.core.ingestion import process_pdf
from app.core.embedder import embed_chunks
from app.core.vector_data import upsert_chunks

with open("tests/sample.pdf", "rb") as file:
    chunks = process_pdf(file.read(),"sample.pdf")

print(f"Total chunks: {len(chunks)}")

chunks_with_embeddings = embed_chunks(chunks)
print(f"First embeddings length: {len(chunks_with_embeddings[0]['embedding'])}")

count = upsert_chunks(chunks_with_embeddings)
print(f"Vector data upserted: {count}")