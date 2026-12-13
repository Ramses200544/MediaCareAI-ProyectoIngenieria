from backend.clinical_ai.services.clinical_ai_services import ClinicalAiService
from backend.core.database import get_db
from backend.clinical_ai.schemas.clinical_ai_schemas import ClinicalAIResponse, ClinicalAIReview
from fastapi import APIRouter, status, Depends
from backend.core.dependencies import get_current_medic
from sqlalchemy.orm import Session
from backend.medicos.models.models_medico import MedicModel

router = APIRouter(prefix="/clinical-ai", tags=["clinical-ai"])

@router.post("/evaluations/{clinical_evaluation_id}/analysis", response_model=ClinicalAIResponse, status_code=status.HTTP_201_CREATED, response_description="Análisis clínico creado exitosamente")

def generate_clinical_ai_analysis(clinical_evaluation_id: int, db: Session = Depends(get_db), medic: MedicModel = Depends(get_current_medic)):
    
    evaluation = ClinicalAiService.generate_analysis(db=db, clinical_evaluation_id=clinical_evaluation_id, medic_id=medic.id)

    return evaluation 

@router.get("/evaluations/{clinical_evaluation_id}/analysis", response_model=list[ClinicalAIResponse], status_code=status.HTTP_200_OK,
response_description="Ha obtenido los análisis clínicos de esta evaluación exitosamente")

def get_clinical_ai_analyses(clinical_evaluation_id: int, db: Session = Depends(get_db), medic: MedicModel = Depends(get_current_medic)):

    analyses = ClinicalAiService.get_analyses_by_evaluation(db=db, clinical_evaluation_id=clinical_evaluation_id, medic_id=medic.id)

    return analyses

@router.patch("/analyses/{analysis_id}/review", response_model= ClinicalAIResponse, status_code=status.HTTP_200_OK)

def review_clinical_ai_analysis(analysis_id: int, review: ClinicalAIReview, db: Session = Depends(get_db), medic: MedicModel = Depends(get_current_medic)):

    analysis = ClinicalAiService.review_analysis(db=db, analysis_id=analysis_id, medic_id=medic.id, review=review) 

    return analysis

    
