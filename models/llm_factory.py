from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from config.settings import settings

class LLMFactory:
    @staticmethod
    def create_openai():
        return ChatOpenAI(
            model=settings.OPENAI_MODEL,
            temperature=settings.TEMPERATURE,
            api_key=settings.OPENAI_API_KEY
        )
    
    @staticmethod
    def create_gemini():
        return ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            temperature=settings.TEMPERATURE,
            google_api_key=settings.GEMINI_API_KEY
        )
    
    @staticmethod
    def create_groq():
        return ChatGroq(
            model=settings.GROQ_MODEL,
            temperature=settings.TEMPERATURE,
            api_key=settings.GROQ_API_KEY
        )
    
    @staticmethod
    def create_qwen():
        qwen_llm = HuggingFaceEndpoint(
            repo_id=settings.QWEN_MODEL,
            task="text-generation",
            max_new_tokens=settings.MAX_NEW_TOKENS,
            do_sample=True,
            temperature=settings.TEMPERATURE,
            repetition_penalty=settings.REPETITION_PENALTY,
            huggingfacehub_api_token=settings.HF_TOKEN
        )
        return ChatHuggingFace(llm=qwen_llm)
    
    @staticmethod
    def create_all_models():
        return {
            "openai_gpt": LLMFactory.create_openai(),
            "gemini_25_pro": LLMFactory.create_gemini(),
            "groq_llama70b": LLMFactory.create_groq(),
            "qwen_72b": LLMFactory.create_qwen()
        }