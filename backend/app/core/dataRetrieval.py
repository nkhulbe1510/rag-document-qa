from app.core.embedder import embed_single_text
from app.core.vector_data import search_chunks
from rank_bm25 import BM25Okapi

# ============================================================
# RETRIEVAL STRATEGY — HYBRID SEARCH (Vector + BM25)
# ============================================================
# This implementation uses Hybrid Search combining:
# 1. Vector Search (Pinecone) — semantic/meaning match
# 2. BM25 — keyword/exact term match
# 3. RRF (Reciprocal Rank Fusion) — merges both ranked lists
#
# Extensions (not implemented — demo scope):
# -------------------------------------------------------
# RE-RANKING (second pass over retrieved candidates):
#   Option A — Cross-Encoder (local ML model, free)
#
#   Option B — Cohere Rerank API:
#
#   Option C — LLM Rerank (GPT-4o-mini rates each chunk 1-10):
#       Flexible but adds latency + cost per query
#
# QUERY REWRITING (before retrieval):
#   Use GPT-4o-mini to rephrase query before embedding bridges vocabulary gap between user query and document
#
# HyDE (Hypothetical Document Embedding):
#   Generate a hypothetical answer first, embed that instead of the raw query — better semantic match
#
#   Step-back Prompting:
#       Rewrite query as broader question before retrieval
#
# ============================================================


# BM25 index — rebuilt when documents are ingested
_bm25_index = None
_bm25_chunks = []


def update_bm25_index(chunks: list[dict]):
    """Rebuild BM25 index with new chunks"""
    global _bm25_index, _bm25_chunks
    _bm25_chunks.extend(chunks)
    tokenized = [chunk["text"].lower().split() for chunk in _bm25_chunks]
    _bm25_index = BM25Okapi(tokenized)


def bm25_search(query: str, top_k: int = 10) -> list[dict]:
    # bm25 keyword search
    if _bm25_index is None:
        return []

    tokenized_query = query.lower().split()
    scores = _bm25_index.get_scores(tokenized_query)

    top_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True,
    )[:top_k]

    return [{**_bm25_chunks[i], "bm25_score": float(scores[i])} for i in top_indices]


def reciprocal_rank_fusion(
    vector_results: list[dict],
    bm25_results: list[dict],
    top_k: int = 5,
    k: int = 60,
) -> list[dict]:
    scores = {}
    chunk_map = {}

    for rank, chunk in enumerate(vector_results):
        doc_id = chunk.get("id") or chunk["text"][:50]
        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank + 1)
        chunk_map[doc_id] = chunk

    for rank, chunk in enumerate(bm25_results):
        doc_id = chunk.get("id") or chunk["text"][:50]
        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank + 1)
        chunk_map[doc_id] = chunk

    sorted_ids = sorted(scores, key=lambda x: scores[x], reverse=True)

    return [chunk_map[doc_id] for doc_id in sorted_ids[:top_k]]


def retrieve(query: str, top_k: int = 5) -> list[dict]:   
    # hybrid
    query_embedding = embed_single_text(query)

    # always run vector search
    vector_results = search_chunks(query_embedding, top_k=top_k * 2)

    # run BM25 if index exists
    if _bm25_index is not None:
        bm25_results = bm25_search(query, top_k=top_k * 2)
        print(f"DEBUG bm25_results count: {len(bm25_results)}")                                                                                                                                                                                   
        result = reciprocal_rank_fusion(vector_results, bm25_results, top_k=top_k)
        print(f"DEBUG rrf result count: {len(result)}")                                                                                                                                                                                           
        return result     

    # fallback to vector only
    return vector_results[:top_k]


