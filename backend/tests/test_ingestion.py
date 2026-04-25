import sys  
sys.path.append(".")

from app.core.ingestion import process_pdf

with open("tests/sample.pdf", "rb") as f:
    chunks = process_pdf(f.read(), "sample.pdf")
    print("Total chunks:", len(chunks))
    print(f"First chunk text: {chunks[0]['text']}")
    print(f"Last chunk text: {chunks[-1]['text']}")
    print(f"First chunk metadata: {chunks[0]['metadata']}")
    print(f"Last chunk metadata: {chunks[-1]['metadata']}")