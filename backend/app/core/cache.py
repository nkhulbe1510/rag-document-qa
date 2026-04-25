import json
import uuid
import numpy as np
import redis
from app.core.logger import logger

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True, socket_connect_timeout=1, socket_timeout=1)

SIMILARITY_THRESHOLD = 0.85
CACHE_TTL = 3600


def cosine_similarity(a: list[float], b: list[float]) -> float:
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def get_cached_response(query_embedding: list[float]) -> dict | None:
    """Check if similar query exists in cache"""
    try:
        keys = redis_client.keys("cache:*")
        for key in keys:
            cached = redis_client.hgetall(key)
            cached_embedding = json.loads(cached["embedding"])
            similarity = cosine_similarity(query_embedding, cached_embedding)
            if similarity >= SIMILARITY_THRESHOLD:
                logger.info("cache_hit", similarity=round(similarity, 4))
                return json.loads(cached["response"])
        return None
    except Exception:
        return None


def set_cached_response(query_embedding: list[float], response: dict):
    """Store response in cache"""
    try:
        key = f"cache:{uuid.uuid4()}"
        redis_client.hset(key, mapping={
            "embedding": json.dumps(query_embedding),
            "response": json.dumps(response)
        })
        redis_client.expire(key, CACHE_TTL)
        logger.info("cache_set", key=key)
    except Exception:
        pass