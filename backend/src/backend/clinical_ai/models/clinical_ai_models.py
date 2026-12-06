from sqlalchemy import (Integer, String, Text, DateTime, func, ForeignKey, CheckConstraint)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import JSONB
from backend.core.database import Base
from datetime import datetime

class ClinicalAiModel(Base):
    __tablename__ = "clinical_ai_analyses"
    
    __table_args__ = (CheckConstraint(
        "status IN ('pending', 'accepted', 'modified', 'rejected')",
        name="chk_ai_analysis_status"
      ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    clinical_evaluation_id: Mapped[int] = mapped_column(Integer, ForeignKey("clinical_evaluations.id"), index=True, nullable=False)
    medic_id: Mapped[int] = mapped_column(Integer, ForeignKey("medics.id"), index=True, nullable=False)
    ai_summary: Mapped[dict] = mapped_column(JSONB, nullable=False)
    final_analysis: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    physician_feedback: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, server_default="pending")
    model_name: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
