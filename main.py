from fastapi import FastAPI, Depends, HTTPException
from src.models import IncidentRequest, IncidentResponse
from src.core.dependencies import get_llm_service
from src.services import LLMService
from src.config.settings import settings

app = FastAPI(title=settings.app.title, version=settings.app.version)

@app.post("/analyze-incident", response_model=IncidentResponse, summary="Analisar descrição de incidente")
async def analyze_incident(request: IncidentRequest, llm: LLMService = Depends(get_llm_service)) -> IncidentResponse:
    """
    Analisa a descrição de um incidente usando um serviço de LLM.

    Args:
        request (IncidentRequest): Dados da requisição contendo a descrição do incidente

    Returns:
        IncidentResponse: Dados estruturados do incidente analisado

    Exemplo de resposta:\n
        {\n
            "data_ocorrencia": <data_ocorrencia>,\n
            "local": <local>,\n
            "tipo_incidente": <tipo_incidente>,\n
            "impacto": <impacto>\n
        }
    """

    if not request.incident_description.strip():
        raise HTTPException(status_code=400, detail="Descrição não pode ser vazia")
    
    try:
        incident_data = await llm.analyze(request.incident_description)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return incident_data