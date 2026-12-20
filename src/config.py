
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Project configuration
PROJECT_NAME = "Invest Telangana Hybrid RAG"

# Document settings
DATA_FOLDER = "data"
SUPPORTED_FILES = [".pdf", ".txt", ".docx"]

# Chunking settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# Retrieval settings
TOP_K = 5
