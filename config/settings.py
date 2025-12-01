import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    HF_TOKEN = os.getenv("HF_TOKEN")
    
    # Model Configuration
    OPENAI_MODEL = "gpt-4.1"
    GEMINI_MODEL = "models/gemini-2.5-pro"
    GROQ_MODEL = "llama-3.3-70b-versatile"
    QWEN_MODEL = "Qwen/Qwen2.5-72B-Instruct"
    
    # Council Settings
    TEMPERATURE = 0.7
    MAX_NEW_TOKENS = 512
    REPETITION_PENALTY = 1.05
    
    # Chairman Selection
    CHAIRMAN = "openai_gpt"  # Options: openai_gpt, gemini_25_pro, groq_llama70b, qwen_72b
    
    @classmethod
    def validate(cls):
        required = ["OPENAI_API_KEY", "GEMINI_API_KEY", "GROQ_API_KEY", "HF_TOKEN"]
        missing = [key for key in required if not getattr(cls, key)]
        if missing:
            raise EnvironmentError(f"Missing required API keys: {', '.join(missing)}")

settings = Settings()