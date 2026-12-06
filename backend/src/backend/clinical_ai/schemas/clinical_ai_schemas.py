from pydantic import BaseModel, model_validator, ConfigDict
from typing import Literal, Self
from datetime import datetime


class ClinicalAISummary(BaseModel):
    clinical_summary: str 
    possible_hypotheses: list[str]
    risk_flags: list[str]
    missing_information: list[str]
    professional_considerations: list[str]

class ClinicalAIReview(BaseModel):
    status: Literal["accepted", "modified", "rejected"]
    final_analysis: ClinicalAISummary | None = None
    physician_feedback: str | None = None

    @model_validator(mode="after")
    def validate_review(self) -> Self:
        if self.status in ("accepted", "modified") and self.final_analysis is None:
            raise ValueError("final_analysis debe contener una versión aceptada o modificada en base con la sugerencia de la IA")
        if self.status == "rejected" and self.final_analysis is not None:
            raise ValueError("final_anaylisis debe contener None en caso de que se rechace la versión preliminar")
        return self 

class ClinicalAIResponse(BaseModel):
    id: int
    clinical_evaluation_id: int
    ai_summary: ClinicalAISummary
    final_analysis: ClinicalAISummary | None = None
    status: Literal["pending","accepted", "modified", "rejected"]
    model_name: str 
    created_at: datetime
    reviewed_at: datetime | None = None
    physician_feedback: str | None = None

    model_config = ConfigDict(from_attributes=True)

    








