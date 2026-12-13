from backend.clinical_ai.repositories.clinical_ai_repositories import ClinicalAiRepository
from backend.clinical.repositories.clinical_repositories import ClinicalRepository
from backend.clinical_ai.models.clinical_ai_models import ClinicalAiModel
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from backend.clinical_ai.cores.ai_models import generate_ai_summary, MODEL_NAME
from sqlalchemy.exc import SQLAlchemyError
from backend.clinical_ai.schemas.clinical_ai_schemas import ClinicalAIReview
from openai import APIConnectionError, RateLimitError, AuthenticationError, APIStatusError

class ClinicalAiService:

    @staticmethod
    def generate_analysis(db: Session, clinical_evaluation_id: int, medic_id: int) -> ClinicalAiModel:

        evaluation = ClinicalRepository.get_evaluation_by_id(db, evaluation_id = clinical_evaluation_id, medic_id = medic_id)
        if evaluation is None or evaluation.medic_id != medic_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evaluación no encontrada")


        existing_ai_analyses = ClinicalAiRepository.get_analyses_by_evaluation(db, clinical_evaluation_id=clinical_evaluation_id)

        for analyses in existing_ai_analyses:
            if analyses.status == "pending":
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Ya existe un análisis clínico pendiente para esta evaluación")

        clinical_context = {
            "consultation_reason": evaluation.consultation_reason,
            "symptoms": evaluation.symptoms,
            "symptom_onset": evaluation.symptom_onset,
            "symptom_evolution": evaluation.symptom_evolution,
            "vital_signs": evaluation.vital_signs,
            "allergies": evaluation.allergies,
            "relevant_antecedents": evaluation.relevant_antecedents,
            "current_medications": evaluation.current_medications,
            "clinical_notes": evaluation.clinical_notes
        }

        try:
           ai_summary = generate_ai_summary(clinical_context)
        
        except APIConnectionError:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail = "El servicio de inteligencia artificial no funciona temporalmente")

        except RateLimitError:
            raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail = "Se ha alcanzado el límite de solicitudes de inteligencia artificial")
        
        except AuthenticationError:
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail = "No fue posible autenticar el servicio de inteligencia artificial")

        except APIStatusError:
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail= "El servicio de inteligencia artificial devolvió un error al procesar la solicitud")

        except ValueError:
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail = "El servicio de inteligencia artificial devolvió una respuesta inválida")


        try:
          new_analysis = ClinicalAiRepository.create_analysis(db, ai_summary=ai_summary, clinical_evaluation_id=clinical_evaluation_id,
          medic_id = medic_id, model_name= MODEL_NAME)
        except SQLAlchemyError:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="PostgreSQL no pudo almacenar el análisis preliminar generado por la inteligencia artifical")

        return new_analysis

    @staticmethod
    def review_analysis(db: Session, analysis_id: int, medic_id: int, review: ClinicalAIReview) -> ClinicalAiModel:

        analysis = ClinicalAiRepository.get_analysis_by_id(db, analysis_id=analysis_id) 
        if analysis is None or analysis.medic_id != medic_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Análisis clínico no encontrado")
        
        if analysis.status != "pending":
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Este análisis ya fue revisado")

        try: 
           updated_analysis = ClinicalAiRepository.update_analysis(db, analysis=analysis, review=review)
        except SQLAlchemyError:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="PostgreSQL no pudo almacenar la solicitud del análisis clínico revisado")

        return updated_analysis

    @staticmethod
    def get_analyses_by_evaluation(db: Session, clinical_evaluation_id: int, medic_id: int) -> list[ClinicalAiModel]:
        
        evaluation = ClinicalRepository.get_evaluation_by_id(db, evaluation_id=clinical_evaluation_id, medic_id=medic_id)
        if evaluation is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evaluación no encontrada")

        analyses = ClinicalAiRepository.get_analyses_by_evaluation(db, clinical_evaluation_id=clinical_evaluation_id)

        return analyses














        
            

        