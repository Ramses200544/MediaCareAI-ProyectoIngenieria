from sqlalchemy.orm import Session
from backend.clinical.models.clinical_models import ClinicalModel
from backend.clinical.schemas.clinical_schemas import ClinicalEvaluationCreate

class ClinicalRepository:

    @staticmethod
    def create_evaluation(db: Session, evaluation: ClinicalEvaluationCreate, medic_id: int) -> ClinicalModel:
        new_evaluation = ClinicalModel(

            medic_id=medic_id, 
            patient_id=evaluation.patient_id,
            consultation_reason=evaluation.consultation_reason,
            symptoms=evaluation.symptoms,
            symptom_onset=evaluation.symptom_onset,
            symptom_evolution=evaluation.symptom_evolution,

            vital_signs=evaluation.vital_signs,
            relevant_antecedents=evaluation.relevant_antecedents,
            allergies=evaluation.allergies,
            current_medications=evaluation.current_medications,
            clinical_notes=evaluation.clinical_notes,

            evaluation_date=evaluation.evaluation_date
        )

        db.add(new_evaluation)
        db.commit()
        db.refresh(new_evaluation)

        return new_evaluation

    @staticmethod
    def get_evaluation_by_id(db: Session, evaluation_id: int, medic_id: int) -> ClinicalModel | None:
        return db.query(ClinicalModel).filter(ClinicalModel.id == evaluation_id, ClinicalModel.medic_id == medic_id).first()

    @staticmethod
    def get_evaluations_by_patient(db: Session, medic_id: int, patient_id: int) -> list[ClinicalModel]: 
        return db.query(ClinicalModel).filter(ClinicalModel.medic_id == medic_id, ClinicalModel.patient_id == patient_id).all()
        






