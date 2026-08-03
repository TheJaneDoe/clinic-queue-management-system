from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Patient
from app.storage import (
    patient_registry,
    doctor_registry,
    emergency_queue,
    normal_queue,
)

router = APIRouter()

@router.get("/queue")
def get_queue():
    return {
        "emergency_queue": emergency_queue,
        "normal_queue": normal_queue
    }

@router.post("/consultations/complete/{patient_id}")
def complete_consultation(
    patient_id: str,
    db: Session = Depends(get_db)
):

    if patient_id not in patient_registry:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    patient = patient_registry[patient_id]

    if patient["status"] != "in_consultation":
        raise HTTPException(
            status_code=400,
            detail="Patient is not currently in consultation"
        )

    assigned_doctor = None

    for doctor in doctor_registry.values():
        if doctor["current_patient"] == patient_id:
            assigned_doctor = doctor
            break

    if assigned_doctor is None:
        raise HTTPException(
            status_code=500,
            detail="Doctor assignment inconsistency detected"
        )

    patient["status"] = "completed"
    db_patient = (
    db.query(Patient)
    .filter(Patient.patient_id == patient_id)
    .first()
)

    if db_patient:
        db_patient.status = "completed"
        db.commit()
    assigned_doctor["status"] = "available"
    assigned_doctor["current_patient"] = None

    return {
        "message": f"Consultation completed for {patient_id}",
        "patient": patient,
        "doctor": assigned_doctor
    }