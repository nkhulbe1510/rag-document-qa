import sys
sys.path.append(".")

from app.core.dataRetrieval import retrieve

query = "what is climate change?"

results = retrieve(query,top_k=3);

print(f"Query: {query}");
print(f"Top {len(results)} results:\n")

for i,result in enumerate(results):
    print(f"Result {i+1}")
    print(f"Score:    {result['score']:.4f}")                                                                                                                                                                                                                                                                                                                                                                                                    
    print(f"File:     {result['filename']}")
    print(f"Page:     {result['page_number']}")                                                                                                                                                                                          
    print(f"Text:     {result['text'][:200]}")
    print()