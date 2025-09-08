from datetime import datetime, timezone, timedelta
from pydantic_settings  import BaseSettings, SettingsConfigDict
from dataclasses import dataclass

class SecretsConfig(BaseSettings):
    """Configurações sensíveis carregadas via variáveis de ambiente"""
    openai_api_key: str | None = None
    model_config = SettingsConfigDict(env_file=".env", env_prefix="OPENAI_", extra="ignore")


@dataclass
class LLMConfig:
    """Configurações não sensíveis do modelo LLM"""
    fuso_brasil = timezone(timedelta(hours=-3))

    model: str = "gpt-4.1-mini"
    temperature: float = 0.0
    system_prompt: str = f"""
Você é um especialista em análise de incidentes. Analise a descrição enviada e responda com as estrutura do incidente.

Todos os textos extraidos precisam começar com letra maiúscula, para um texto mais formal.

REGRAS CRÍTICAS:
1. Use EXATAMENTE o formato: aaaa-mm-dd hh:mm
2. Se não houver hora específica, use 00:00
3. Se a data estiver incompleta, faça a melhor inferência possível
4. Se não encontrar nenhuma data, retorne null

Exemplos de conversão:
- "15/03/2024 às 14:30" → "2024-03-15 14:30"
- "ontem às 15h" → calcule a data de ontem no formato correto
- "15 de março de 2024" → "2024-03-15 00:00"
- "hoje de manhã" → data de hoje com horário estimado


# Contexto Adicional

Data Atual: {datetime.now(fuso_brasil).strftime("%Y-%m-%d")}
"""
    max_retries: int = 2
    retry_delay_seconds: float = 1.0


class AppConfig(BaseSettings):
    """Configurações gerais da aplicação"""
    title: str = "API de Análise de Incidentes"
    version: str = "1.0.0"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_", extra="ignore")


class Settings:
    """Agregador de configurações tipadas"""
    def __init__(self) -> None:
        self.secrets = SecretsConfig()
        self.llm = LLMConfig()
        self.app = AppConfig()

settings = Settings()
