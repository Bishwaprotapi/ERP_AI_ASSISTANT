import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # Server Configuration
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # Database Configuration
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'database', 'ai.db')
    
    # AI Model Configuration (KoboldCpp + Qwen2.5)
    LLM_API_URL = os.getenv('LLM_API_URL', 'http://localhost:5001/v1/chat/completions')
    LLM_MODEL = os.getenv('LLM_MODEL', 'Qwen/Qwen2.5-7B-Instruct')
    LLM_MAX_TOKENS = int(os.getenv('LLM_MAX_TOKENS', 2048))
    LLM_TEMPERATURE = float(os.getenv('LLM_TEMPERATURE', 0.7))
    
    # Embedding Configuration
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
    EMBEDDING_DEVICE = os.getenv('EMBEDDING_DEVICE', 'cpu')
    
    # Vector Store Configuration
    VECTORSTORE_PATH = os.path.join(os.path.dirname(__file__), 'vectorstore')
    FAISS_INDEX_PATH = os.path.join(VECTORSTORE_PATH, 'faiss_index.bin')
    METADATA_PATH = os.path.join(VECTORSTORE_PATH, 'metadata.pkl')
    
    # Knowledge Base Configuration
    KNOWLEDGE_BASE_PATH = os.path.join(os.path.dirname(__file__), 'knowledge_base')
    
    # Document Configuration
    DOCUMENTS_PATH = os.path.join(os.path.dirname(__file__), 'documents')
    UPLOADS_PATH = os.path.join(os.path.dirname(__file__), 'uploads')
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt', 'doc'}
    MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB
    
    # RAG Configuration
    CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', 500))
    CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', 50))
    TOP_K_RESULTS = int(os.getenv('TOP_K_RESULTS', 3))
    
    # Logging Configuration
    LOGS_PATH = os.path.join(os.path.dirname(__file__), 'logs')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Chat Configuration
    MAX_CONTEXT_LENGTH = int(os.getenv('MAX_CONTEXT_LENGTH', 10))
    SESSION_TIMEOUT = int(os.getenv('SESSION_TIMEOUT', 3600))  # 1 hour
    
    # Language Support
    SUPPORTED_LANGUAGES = ['en', 'bn']
    DEFAULT_LANGUAGE = 'en'
