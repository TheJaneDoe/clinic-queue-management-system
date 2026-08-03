from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Patient
from app.schemas import PatientCreate
from app.storage import (
    patient_registry,
    emergency_queue,
    normal_queue,
)

router = APIRouter()

@router.post("/patients")
def register_patient(
    patient: PatientCreate,
    db: Session = Depends(get_db)
):
    # global token_counter

    existing_patients = db.query(Patient).count()

    token_counter = existing_patients + 1
    patient_id = f"P{token_counter:03}"

    patient_data = {
        "patient_id": patient_id,
        "token": token_counter,
        "name": patient.name,
        "age": patient.age,
        "priority": patient.priority,
        "status": "waiting"
    }

    patient_registry[patient_id] = patient_data
    db_patient = Patient(
    patient_id=patient_id,
    token=token_counter,
    name=patient.name,
    age=patient.age,
    priority=patient.priority,
    status="waiting"
    )

    db.add(db_patient)
    db.commit()
    if patient.priority.lower() == "emergency":
        emergency_queue.append(patient_id)
    else:
        normal_queue.append(patient_id)

    # token_counter += 1

    return patient_data

@router.get("/patients")
def get_patients(
    db: Session = Depends(get_db)
):

    patients = db.query(Patient).all()

    result = []

    for patient in patients:

        result.append({
            "patient_id": patient.patient_id,
            "token": patient.token,
            "name": patient.name,
            "age": patient.age,
            "priority": patient.priority,
            "status": patient.status
        })

    return result