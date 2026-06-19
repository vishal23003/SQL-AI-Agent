import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    DATABASE_URI = os.getenv(
        "DATABASE_URI",
        "postgresql+psycopg2://analytics:Analytics2026@141.148.192.57:5434/Training"
    )

    PGVECTOR_URI = DATABASE_URI

    PGVECTOR_HOST = "141.148.192.57"
    PGVECTOR_PORT = "5434"
    PGVECTOR_DB = "Training"

    LLM_BASE_URL = "https://ai.omfysgroup.com/v1"

    LLM_API_KEY = "dummy"

    LLM_MODEL = "qwen-multimodal"

    LLM_TEMPERATURE = 0

    LLM_MAX_TOKENS = 500

    MAX_RESULT_ROWS = 20

    MAX_ITERATIONS = 5

    AGENT_VERBOSE = True

    ALLOW_WRITE_OPERATIONS = False

    ENABLE_VECTOR_CONTEXT = True


config = Config()
