import sys                                                                                                                                                                                                                                      
sys.path.append(".")

from app.core.dataRetrieval import retrieve
from app.core.generator import generate_answer
                                                                                                                                                                                                                                                    
query = "what is climate change?"
                                                                                                                                                                                                                                                    
print(f"Query: {query}\n")                                                                                                                                                                                                                      
print("Retrieving chunks...")
chunks = retrieve(query, top_k=3)                                                                                                                                                                                                                 
   
print("Generating answer...\n")                                                                                                                                                                                                                   
result = generate_answer(query, chunks)                                                                                                                                                                                                         

print(f"Answer:\n{result['answer']}")    

#for debugging
#print(f"\nTokens used: {result['tokens_used']}")
#print(f"\nSources:")                                                                                                                                                                                                                              
#for source in result['sources']:                                                                                                                                                                                                                
    #print(f"  - {source['filename']} page {source['page_number']}: {source['text'][:100]}...")