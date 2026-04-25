from openai import OpenAI
from app.config import settings
import langsmith
import re

client = OpenAI(api_key=settings.openai_api_key)


def get_chunk_field(chunk: dict, *keys: str, default="unknown"):
    """Helper to get field from chunk — handles flat and nested metadata"""
    for key in keys:
        if key in chunk:
            return chunk[key]
    metadata = chunk.get("metadata", {})
    for key in keys:
        if key in metadata:
            return metadata[key]
    return default


def build_prompt(query: str, chunks: list[dict]) -> str:
    """Build prompt with retrieved chunks as context"""
    context = ""
    for i, chunk in enumerate(chunks):
        filename = get_chunk_field(chunk, "filename")
        page_number = get_chunk_field(chunk, "page_number", "page_num", default="?")

        text = chunk["text"]
        text = ' '.join(chunk["text"].split())                                                                                          
        context += f"--- Source {i+1} (File: {filename}, Page: {page_number}) ---\n"
       # context += f"{chunk['text']}\n\n"
        context += f"{text}\n\n"

  #  prompt = f"""You are a helpful assistant. Answer the question using ONLY the context provided below.
 # If the answer is not in the context, say "I don't have enough information to answer this."

  #Context:
  #{context}

  #Question: {query}

  #Answer:"""
    prompt = f"""You are a helpful assistant. Answer the question based on the context provided below.                                                                                                                                                
    The context may be extracted from a larger document and contain partial sentences — synthesize the best answer you can.                                                                                                                         
    Only if there is genuinely no relevant information at all, say "I don't have enough information to answer this."                                                                                                                                  
                     
    Context:                                                                                                                                                                                                                                          
    {context}                                                                                                                                                                                                                                       
                                                                                                                                                                                                                                                    
    Question: {query}  
                                                                                                                                                                                                                                                    
    Answer:"""

    return prompt

#@langsmith.traceable(name="generate_answer")
def generate_answer(query: str, chunks: list[dict]) -> dict:
    """Send query + chunks to GPT-4o and get answer"""
    prompt = build_prompt(query, chunks)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that answers questions based on provided documents.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": [
            {
                "filename": get_chunk_field(chunk, "filename"),
                "page_number": get_chunk_field(
                    chunk, "page_number", "page_num", default="?"
                ),
                "text": chunk["text"][:200],
            }
            for chunk in chunks
        ],
        "tokens_used": response.usage.total_tokens,
    }