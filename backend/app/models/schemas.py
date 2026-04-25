from pydantic import BaseModel                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                    
   
class QueryRequest(BaseModel):                                                                                                                                                                                                                    
    question: str                                                                                                                                                                                                                               
    top_k: int = 5


class SourceModel(BaseModel):
    filename: str
    page_number: float                                                                                                                                                                                                                            
    text: str
                                                                                                                                                                                                                                                    
                                                                                                                                                                                                                                                  
class QueryResponse(BaseModel):
    answer: str
    sources: list[SourceModel]
    tokens_used: int


class IngestResponse(BaseModel):
    filename: str
    chunks_stored: int                                                                                                                                                                                                                            
    message: str