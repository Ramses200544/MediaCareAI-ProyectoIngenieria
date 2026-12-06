from backend.clinical.schemas.clinical_schemas import ClinicalEvaluationCreate
from backend.clinical.repositories.clinical_repositories import ClinicalRepository
from backend.pacientes.repositories.pacientes_repository import PatientRepository
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

class ClinicalService:

    @staticmethod
    def create_evaluation(db: Session, data_eva: ClinicalEvaluationCreate, medic_id: int) -> ClinicalModel:

        existing_patient = PatientRepository.get_patient_by_id(db, patient_id=data_eva.patient_id, medic_id=medic_id)
        if existing_patient is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paciente no encontrado o médico no asociado")

        new_evaluation = ClinicalRepository.create_evaluation(db, evaluation = data_eva, medic_id = medic_id)

        return new_evaluation

    @staticmethod
    def get_evaluation_by_id(db: Session, evaluation_id: int, medic_id: int) -> ClinicalModel:

        existing_evaluation = ClinicalRepository.get_evaluation_by_id(db, evaluation_id= evaluation_id, medic_id=medic_id)
        if existing_evaluation is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Esta evaluación no existe")
        
        return existing_evaluation

    @staticmethod
    def get_evaluations_by_patient(db: Session, patient_id: int, medic_id: int) -> list[ClinicalModel]:

        existing_patient = PatientRepository.get_patient_by_id(db, patient_id=patient_id, medic_id=medic_id)
        if existing_patient is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Paciente no encontrado")
        
        get_evaluation = ClinicalRepository.get_evaluations_by_patient(db=db, patient_id=patient_id, medic_id=medic_id)
        
        return get_evaluation

        





        
        