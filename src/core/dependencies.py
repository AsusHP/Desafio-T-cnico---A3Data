from functools import lru_cache
from src.services import OpenAIService
from src.utils.logging import get_logger

logger = get_logger(__name__)

@lru_cache(maxsize=1)
def get_llm_service():
    """
    Cria e retorna uma instância do serviço de LLM (Large Language Model).
    """
    service = OpenAIService()
    logger.info("llm_service_dependency_created")
    return service
