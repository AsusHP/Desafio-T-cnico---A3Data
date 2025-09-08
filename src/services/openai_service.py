import asyncio

from openai import AsyncOpenAI
from .llm_service import LLMService
from src.models.schemas import IncidentResponse
from src.config.settings import settings

class OpenAIService(LLMService):
    """
    Serviço de integração com a API da OpenAI para análise de incidentes.

    Esta classe implementa a interface LLMService e fornece funcionalidades para
    processar e analisar textos de incidentes utilizando modelos de linguagem da OpenAI.
    """
    def __init__(self) -> None:        
        try:
            self.client = AsyncOpenAI(api_key=settings.secrets.openai_api_key)
            self.cfg = settings.llm
        except Exception as e:
            raise

    async def _call_api(self, prompt: str, attempt: int = 1) -> IncidentResponse:
        """
        Chama a API do OpenAI para analisar um prompt e retornar uma resposta estruturada.
        Este método implementa um mecanismo de retry automático em caso de falhas,
        fazendo até o número máximo de tentativas configurado antes de falhar definitivamente.

        Args:
            prompt (str): O texto do prompt a ser enviado para a API do OpenAI
            attempt (int, optional): Número da tentativa atual. Padrão é 1.
        Returns:
            IncidentResponse: Objeto estruturado contendo a resposta parseada da API
        Raises:
            Exception: Re-propaga a exceção original após esgotar todas as tentativas de retry
        """
                
        try:
            response = await self.client.beta.chat.completions.parse(
                model=self.cfg.model,
                messages=[
                    {"role": "system", "content": self.cfg.system_prompt},
                    {"role": "user", "content": prompt},
                ],
                temperature=self.cfg.temperature,
                response_format=IncidentResponse
            )

            return response.choices[0].message.parsed
        
        except Exception as e:
            
            if attempt <= self.cfg.max_retries:
                await asyncio.sleep(self.cfg.retry_delay_seconds)
                return await self._call_api(prompt, attempt + 1)
            
            raise e

    async def preprocess_incident(self, text: str) -> str:
        """Pipeline simples de pré-processamento do texto do incidente"""

        return text.lower().replace('\n', ' ').replace('\r', ' ').replace(',', '').strip()

    async def analyze(self, text: str) -> IncidentResponse:

        prompt = await self.preprocess_incident(text)

        try:
            api_return = await self._call_api(prompt)
            
        except Exception as e:
            raise e

        return api_return
