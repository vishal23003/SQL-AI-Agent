import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Database
    DATABASE_URI = os.getenv("DATABASE_URI")
    PGVECTOR_URI = DATABASE_URI

    PGVECTOR_HOST = os.getenv("PGVECTOR_HOST")
    PGVECTOR_PORT = os.getenv("PGVECTOR_PORT")
    PGVECTOR_DB = os.getenv("PGVECTOR_DB")

    # LLM
    LLM_BASE_URL = os.getenv("LLM_BASE_URL")
    LLM_API_KEY = os.getenv("LLM_API_KEY")
    LLM_MODEL = os.getenv("LLM_MODEL", "qwen-multimodal")

    # Model Configuration
    LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0"))
    LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "500"))

    # Agent Configuration
    MAX_RESULT_ROWS = int(os.getenv("MAX_RESULT_ROWS", "20"))
    MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "5"))

    AGENT_VERBOSE = os.getenv("AGENT_VERBOSE", "True").lower() == "true"
    ALLOW_WRITE_OPERATIONS = os.getenv("ALLOW_WRITE_OPERATIONS", "False").lower() == "true"
    ENABLE_VECTOR_CONTEXT = os.getenv("ENABLE_VECTOR_CONTEXT", "True").lower() == "true"


config = Config()