from src.models import IncidentResponse
from abc import ABC, abstractmethod


class LLMService(ABC):
    """
    Interface abstrata para serviços de análise de incidentes usando Large Language Models.
    Esta interface define o contrato base para implementações de serviços LLM, permitindo
    a criação de uma estrutura robusta para testes e possibilitando múltiplas implementações
    de diferentes provedores de LLM (OpenAI, Claude, etc.).
    Methods:
        analyze: Analisa o texto do incidente e retorna resposta estruturada
        preprocess_incident: Aplica pipeline de pré-processamento ao texto
    """

    @abstractmethod
    async def analyze(self, text: str) -> IncidentResponse:
        """
        Analisa um texto de incidente e retorna uma resposta estruturada.

        Args:
            text (str): O texto do incidente a ser analisado pelo modelo de linguagem.

        Returns:
            IncidentResponse: Objeto contendo a análise estruturada do incidente,
                            extraídas pelo LLM.

        Raises:
            NotImplementedError: Este método deve ser implementado pelas classes filhas.
        """
        raise NotImplementedError
    
    @abstractmethod
    async def preprocess_incident(self, text: str) -> str:
        """
        Pré-processa o texto de um incidente antes da análise.

        Args:
            text (str): Texto bruto do incidente a ser processado.

        Returns:
            str: Texto processado e limpo, pronto para análise.

        Raises:
            NotImplementedError: Este método deve ser implementado pelas classes filhas.
        """
        raise NotImplementedError
