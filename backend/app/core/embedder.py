from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.openai_api_key)

def embed_chunks(chunks: list[dict]) -> list[dict]:
    #adding embedding vector to each chunk
    texts = [chunk["text"] for chunk in chunks]

    response = client.embeddings.create(model="text-embedding-3-small", input=texts)

    for i, chunk in enumerate(chunks):
        chunk["embedding"] = response.data[i].embedding

    return chunks

def embed_single_text(text: str) -> list[float]:
    response = client.embeddings.create(model="text-embedding-3-small", input=[text])
    return response.data[0].embedding


