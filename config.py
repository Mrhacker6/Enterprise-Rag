import os 
from dotenv import load_dotenv
load_dotenv()

class Settings:
    GEMINI_KEY = os.getenv("GEMINI_KEY")
    QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
    QDRANT_CLUSTER_ENDPOINT = os.getenv("QDRANT_CLUSTER_ENDPOINT")
    QDRANT_COLLECTION_NAME = "enterprise-rag"
    GRQO_FALLBACK_API_KEY = os.getenv("GRQO_FALLBACK_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = "llama-3.1-8b-instant"
    NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
    PORTKEY_API_KEY = os.getenv("PORTKEY_API_KEY")
    GOOGLE_NVIDIA_KEY = os.getenv("GOOGLE_NVIDIA_KEY")
    PORTKEY_GATEWAY_CONFIG = os.getenv("PORTKEY_GATEWAY_CONFIG")
    GROQ_PORT = os.getenv("GROQ_PORT")


setting = Settings()    