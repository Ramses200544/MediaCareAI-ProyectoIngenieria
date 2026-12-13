from sqlalchemy.orm import Session
from backend.clinical_ai.models.clinical_ai_models import ClinicalAiModel
from backend.clinical_ai.schemas.clinical_ai_schemas import ClinicalAISummary, ClinicalAIReview
from copy import deepcopy
from datetime import datetime, timezone
from sqlalchemy.exc import SQLAlchemyError
import copy

class ClinicalAiRepository:

    @staticmethod
    def create_analysis(db: Session, ai_summary: ClinicalAISummary, clinical_evaluation_id: int, medic_id: int, model_name: str):
        new_analysis = ClinicalAiModel(

            medic_id=medic_id,
            clinical_evaluation_id=clinical_evaluation_id,
            ai_summary=ai_summary.model_dump(),

            final_analysis=None,
            physician_feedback=None,
            status="pending",
            model_name=model_name,
            reviewed_at=None
        )

        db.add(new_analysis)
        try:
           db.commit()
        except SQLAlchemyError:
            db.rollback()
            raise
        db.refresh(new_analysis)

        return new_analysis

    @staticmethod
    def get_analyses_by_evaluation(db: Session, clinical_evaluation_id: int):
        return db.query(ClinicalAiModel).filter(ClinicalAiModel.clinical_evaluation_id == clinical_evaluation_id).all()

    @staticmethod
    def get_analysis_by_id(db: Session, analysis_id: int) -> ClinicalAiModel | None:
        return db.query(ClinicalAiModel).filter(ClinicalAiModel.id == analysis_id).first()
    
    @staticmethod
    def update_analysis(db: Session, analysis: ClinicalAiModel, review: ClinicalAIReview) -> ClinicalAiModel:
        if review.status == "accepted":
            analysis.final_analysis = copy.deepcopy(analysis.ai_summary)

        elif review.status == "modified":
            analysis.final_analysis = review.final_analysis.model_dump()

        else:
            analysis.final_analysis = None
        
        analysis.status = review.status
        analysis.physician_feedback = review.physician_feedback
        analysis.reviewed_at = datetime.now(timezone.utc)

        try:
          db.commit()
        except SQLAlchemyError:
          db.rollback()
          raise

        db.refresh(analysis)

        return analysis


