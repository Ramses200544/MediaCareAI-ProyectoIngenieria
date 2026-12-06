from fastapi import APIRouter, Depends, status
from backend.clinical.schemas.clinical_schemas import ClinicalEvaluationCreate, ClinicalEvaluationResponse
from backend.clinical.services.clinical_services import ClinicalService
from sqlalchemy.orm import Session
from backend.core.database import get_db
from backend.core.dependencies import get_current_medic
from backend.medicos.models.models_medico import MedicModel

router = APIRouter(prefix="/clinical", tags=["clinical"])

@router.post("/evaluations", response_model= ClinicalEvaluationResponse, status_code=status.HTTP_201_CREATED, response_description="Ha creado una nueva evaluación exitosamente")

def create_evaluation(data_eva: ClinicalEvaluationCreate, db: Session = Depends(get_db), current_medic: MedicModel = Depends(get_current_medic)):
    
    new_evaluation = ClinicalService.create_evaluation(data_eva=data_eva, db=db, medic_id=current_medic.id)

    return new_evaluation

@router.get("/patients/{patient_id}/evaluations", response_model= list[ClinicalEvaluationResponse], status_code=status.HTTP_200_OK, 
response_description="Ha obtenido exitosamente las evaluaciones de este paciente!")

def get_evaluations_by_patient(patient_id: int, db: Session = Depends(get_db), current_medic: MedicModel = Depends(get_current_medic)):

    print("MEDIC ID AUTENTICADO:", current_medic.id)
    print("PATIENT ID SOLICITADO:", patient_id)

    patient_evaluations = ClinicalService.get_evaluations_by_patient(db=db, patient_id=patient_id, medic_id=current_medic.id)

    return patient_evaluations