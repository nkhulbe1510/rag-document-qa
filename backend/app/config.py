from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    pinecone_api_key: str
    pinecone_index_name: str
    aws_bucket_name: str
    api_secret_key: str
    langchain_api_key: str = ""
    langchain_tracing_v2: str = "false"
    langchain_project: str = "rag-document-qa"

    class Config:
    	env_file = ".env"


settings = Settings()