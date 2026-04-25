from pinecone import Pinecone
from app.config import settings

pc = Pinecone(api_key=settings.pinecone_api_key)
index = pc.Index(settings.pinecone_index_name)

def upsert_chunks(chunks: list[dict]) -> int:
    #store embedded chunks in pinecone, return number of chunks upserted
    vectors = []
    for chunk in chunks:
        vector_id = f"{chunk['metadata']['filename']}-{chunk['metadata']['page_number']}-{chunk['metadata']['chunk_index']}"
        vectors.append({
            "id": vector_id,
            "values": chunk["embedding"],
            "metadata": {
                "text": chunk["text"],
                **chunk["metadata"]
            }
        })
    index.upsert(vectors=vectors)
    return len(vectors)

def search_chunks(query: list[float], top_k: int = 5) -> list[dict]:
    #search pinecone for most similar chunks
    results = index.query(vector=query, top_k=top_k, include_metadata=True)
  #  return results.matches
    return [{"text": match.metadata["text"], "score": match.score, **match.metadata} for match in results.matches]


