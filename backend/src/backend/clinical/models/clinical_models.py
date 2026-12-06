from sqlalchemy import (ForeignKey, String, Integer, Text, DateTime)
from sqlalchemy.orm import Mapped, mapped_column
from backend.core.database import Base
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from datetime import datetime

class ClinicalModel(Base):
    __tablename__ = "clinical_evaluations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    medic_id: Mapped[int] = mapped_column(ForeignKey("medics.id"), index=True, nullable=False)
    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"), index=True, nullable=False)
    consultation_reason: Mapped[str] = mapped_column(Text, nullable=False)
    symptoms: Mapped[list] = mapped_column(JSONB, nullable=False)
    symptom_onset: Mapped[str] = mapped_column(Text, nullable=False)
    symptom_evolution: Mapped[str] = mapped_column(Text, nullable=False)
    vital_signs: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    relevant_antecedents: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    allergies: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    current_medications: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    clinical_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    evaluation_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    






    