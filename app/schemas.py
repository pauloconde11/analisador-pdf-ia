from pydantic import BaseModel, Field
from typing import List, Optional

class CostEstimate(BaseModel):
    total_tokens: int
    prompt_tokens: int
    completion_tokens: int
    total_cost_usd: float

class AnalysisResponse(BaseModel):
    type: str = Field(default="text")
    text: str = Field(description="Resposta em Markdown com títulos e listas")
    source: str = Field(description="Nome do documento ou N/A")
    suggestions: List[str] = Field(
        description="Exatamente 3 perguntas de acompanhamento", 
        min_items=3, 
        max_items=3
    )
    cost_estimate: Optional[CostEstimate] = None