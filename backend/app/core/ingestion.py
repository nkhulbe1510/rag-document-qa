import io
import pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_text_from_pdf(file_bytes: bytes) -> list[dict]:
    #extract text from pdf, and gives list of dicts with page number and text
    pdf_reader = pypdf.PdfReader(io.BytesIO(file_bytes))
    pages = []
    for i, page in enumerate(pdf_reader.pages):
        text = page.extract_text()
        if text and text.strip():
            pages.append({
                "page_number": i + 1,
                "text": text.strip()
        })
    return pages


def chunk_pages(pages: list[dict], filename: str) -> list[dict]:
    #split pages into chunks of 512 characters with 50 character overlap(~10% of chunk size), this can be changed as per query results.
    #returns list of text and metadata for each chunk
    splitter = RecursiveCharacterTextSplitter(chunk_size=512, chunk_overlap=50, separators=["\n\n", "\n", ".", ",", " ", ""])
    chunks = []
    for page in pages:
        split_text = splitter.split_text(page["text"])
        for i, split in enumerate(split_text):
            chunks.append({				
                "text": split,
                "metadata": {
                    "chunk_index": i,
                    "filename": filename,
                    "page_number": page["page_number"]		
                }
            })
    return chunks

def process_pdf(file_bytes: bytes, filename: str) -> list[dict]:
    #pipeline: extract text from pdf and split into chunks with metadata
    pages = extract_text_from_pdf(file_bytes)
    chunks = chunk_pages(pages, filename)
    return chunks