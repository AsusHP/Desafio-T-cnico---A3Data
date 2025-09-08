# API de Análise de Incidentes - A3Data

API desenvolvida em FastAPI que utiliza modelos OpenAI para análise automatizada de descrições de incidentes, extraindo informações estruturadas como data de ocorrência, local, tipo de incidente e impacto.

## Instalação

A implementação da API requer que o Docker esteja instalado. Com o Docker instalado, siga os passos abaixo:

1. Crie um arquivo `.env` na raiz do projeto com as variáveis de ambiente necessárias. Você pode usar o arquivo `.env.example` como referência.

O arquivo `.env` deve conter a seguinte variável:

```bash
OPENAI_API_KEY=sua_chave_openai_aqui
```

**Nota:** A variavel `PORT` é opcional e, se não for definida, a API será exposta ao host local na porta `8000` por padrão.

2. Execute o comando:

```bash
docker compose -f 'docker-compose.yml' up -d --build
```

**Nota:** Caso a imagem do Docker já tenha sido construída anteriormente, você pode iniciar o contêiner somente com:

```bash
docker compose -f 'docker-compose.yml' up -d
```

### Ambiente de Desenvolvimento

Para rodar a API em um ambiente de desenvolvimento, siga os passos abaixo:

1. Crie o arquivo `.env` conforme descrito acima.

2. Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
```

3. Inicialize o ambiente virtual:
````bash
# No Windows
.venv\Scripts\activate
````

```bash
# No Linux ou MacOS
source .venv/bin/activate
```

4. Instale as dependências:

```bash
pip install -r requirements.txt
```

5. Execute a aplicação:

```bash
fastapi dev main.py
```

## API

A API contém um único endpoint:
- `POST /analyze-incident`: Recebe a descrição textual de um incidente via body da requisição.

Por utilizarmos o FastAPI, a documentação interativa da API estará disponível em:

http://localhost:8000/docs

### Estrutura da Requisição

```python
class IncidentRequest(BaseModel):
    incident_description: str
```

### Estrutura da Resposta

```python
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
```

### Exemplo de Uso

**Requisição:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/analyze-incident' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{"incident_description": "Ontem às 14h, no escritório de São Paulo, houve uma falha no servidor principal que afetou o sistema de faturamento por 2 horas."}'
```

**Resposta:**
```json
{
  "data_ocorrencia": "2025-09-06 14:00",
  "local": "Escritório de São Paulo",
  "tipo_incidente": "Falha no Servidor Principal",
  "impacto": "Afetou o sistema de faturamento por 2 horas"
}
```