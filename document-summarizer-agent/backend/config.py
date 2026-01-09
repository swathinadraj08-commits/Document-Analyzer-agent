"""Configuration for OpenRouter API and application settings."""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "YOUR_OPENROUTER_KEY")
OPENROUTER_MODEL = "meta-llama/llama-3.2-3b-instruct"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Application Settings
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
PORT = int(os.getenv("PORT", 5000))
HOST = os.getenv("HOST", "0.0.0.0")

# Document Processing
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150

# LLM Parameters
MAX_TOKENS = 2000
TEMPERATURE = 0.3
