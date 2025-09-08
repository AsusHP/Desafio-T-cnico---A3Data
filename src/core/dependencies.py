from functools import lru_cache
from src.services import OpenAIService

@lru_cache(maxsize=1)
def get_llm_service():
    """
    Cria e retorna uma instância do serviço de LLM (Large Language Model).
    """
    service = OpenAIService()
    return service
