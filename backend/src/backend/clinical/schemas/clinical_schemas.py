from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ClinicalEvaluationCreate(BaseModel):
    patient_id: int 
    consultation_reason: str
    symptoms: list[str]
    symptom_onset: str
    symptom_evolution: str

    vital_signs: dict | None = None
    relevant_antecedents: dict | None = None
    allergies: dict | None = None
    current_medications: dict | None = None
    clinical_notes: str | None = None

    evaluation_date: datetime

class ClinicalEvaluationResponse(BaseModel):
    id: int
    medic_id: int
    patient_id: int

    consultation_reason: str 
    symptoms: list[str]
    symptom_onset: str
    symptom_evolution: str

    vital_signs: dict | None = None
    relevant_antecedents: dict | None = None
    allergies: dict | None = None
    current_medications: dict | None = None
    clinical_notes: str | None = None

    evaluation_date: datetime
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)