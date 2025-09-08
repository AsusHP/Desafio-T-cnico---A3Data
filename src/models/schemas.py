from pydantic import BaseModel, Field
from typing import Optional

class IncidentRequest(BaseModel):
    incident_description: str

class IncidentResponse(BaseModel):
    data_ocorrencia: Optional[str] = Field(
        None,
        description='Data e hora da ocorrência, precisam seguir o padrão aaaa-mm-dd hh:mm'
    )
    local: str = Field(
        ...,
        description='Local onde o incidente ocorreu'
    )
    tipo_incidente: str = Field(
        ...,
        description='Tipo/Categoria do incidente'
    )
    impacto: str = Field(
        ...,
        description='Descrição do impacto gerado pelo incidente'
    )