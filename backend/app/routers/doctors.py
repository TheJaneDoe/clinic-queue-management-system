from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Patient
from app.storage import (
    doctor_registry,
    patient_registry,
    emergency_queue,
    normal_queue,
    queue_lock,
)

router = APIRouter()

@router.get("/doctors")
def get_doctors():
    return doctor_registry

@router.post("/doctors/{doctor_id}/next")
def assign_patient_to_doctor(
    doctor_id: str,
    db: Session = Depends(get_db)
):

    if doctor_id not in doctor_registry:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    doctor = doctor_registry[doctor_id]

    if doctor["status"] == "busy":
        raise HTTPException(
            status_code=409,
            detail="Doctor is already treating a patient"
        )

    with queue_lock:

        if len(emergency_queue) == 0 and len(normal_queue) == 0:
            raise HTTPException(
                status_code=404,
                detail="No patients waiting"
            )

        if len(emergency_queue) > 0:
            patient_id = emergency_queue.pop(0)
        else:
            patient_id = normal_queue.pop(0)

    patient_registry[patient_id]["status"] = "in_consultation"

    db_patient = (
    db.query(Patient)
    .filter(Patient.patient_id == patient_id)
    .first()
)

    if db_patient:
        db_patient.status = "in_consultation"
        db.commit()

    doctor["status"] = "busy"
    doctor["current_patient"] = patient_id

    return {
        "doctor": doctor,
        "patient": patient_registry[patient_id]
    }