from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import engine
from models import Base
from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends
from models import Patient
from threading import Lock
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

patient_registry = {}
normal_queue = []
emergency_queue = []
queue_lock = Lock()
token_counter = 1
doctor_registry = {
    "D001": {
        "doctor_id": "D001",
        "name": "Dr. Sharma",
        "status": "available",
        "current_patient": None
    },
    "D002": {
        "doctor_id": "D002",
        "name": "Dr. Patel",
        "status": "available",
        "current_patient": None
    }
}

class PatientCreate(BaseModel):
    name: str
    age: int
    priority: str


@app.get("/")
def root():
    return {"message": "Clinic Queue Management System API is running"}

@app.post("/patients")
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

@app.get("/patients")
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

@app.get("/queue")
def get_queue():
    return {
        "emergency_queue": emergency_queue,
        "normal_queue": normal_queue
    }

# @app.post("/doctors/next")
# def assign_next_patient():

#     if len(waiting_queue) == 0:
#         return {
#             "message": "No patients waiting"
#         }

#     if len(emergency_queue) > 0:
#         patient_id = emergency_queue.pop(0)
#     elif len(normal_queue) > 0:
#         patient_id = normal_queue.pop(0)
#     else:
#         raise HTTPException(...)

#     patient_registry[patient_id]["status"] = "in_consultation"

#     return patient_registry[patient_id]

@app.post("/consultations/complete/{patient_id}")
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


    # if patient_id not in patient_registry:
    #     raise HTTPException(
    #         status_code=404,
    #         detail="Patient not found"
    #     )

    # patient = patient_registry[patient_id]

    # if patient["status"] != "in_consultation":
    #     raise HTTPException(
    #         status_code=400,
    #         detail="Patient is not currently in consultation"
    #     )

    # assigned_doctor = None

    # for doctor in doctor_registry.values():
    #     if doctor["current_patient"] == patient_id:
    #         assigned_doctor = doctor
    #         break

    # if assigned_doctor is None:
    #     raise HTTPException(
    #         status_code=500,
    #         detail="Doctor assignment inconsistency detected"
    #     )

    # patient["status"] = "completed"

    # assigned_doctor["status"] = "available"
    # assigned_doctor["current_patient"] = None

    # return {
    #     "message": f"Consultation completed for {patient_id}",
    #     "patient": patient,
    #     "doctor": assigned_doctor
    # }

@app.get("/doctors")
def get_doctors():
    return doctor_registry

@app.post("/doctors/{doctor_id}/next")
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


@app.get("/analytics")
def get_analytics():

    total_patients = len(patient_registry)

    waiting_patients = 0
    consultation_patients = 0
    completed_patients = 0

    for patient in patient_registry.values():

        if patient["status"] == "waiting":
            waiting_patients += 1

        elif patient["status"] == "in_consultation":
            consultation_patients += 1

        elif patient["status"] == "completed":
            completed_patients += 1

    available_doctors = 0
    busy_doctors = 0

    for doctor in doctor_registry.values():

        if doctor["status"] == "available":
            available_doctors += 1

        else:
            busy_doctors += 1

    total_doctors = len(doctor_registry)

    doctor_utilization = (
        busy_doctors / total_doctors
    ) * 100

    average_wait_time = (
        len(normal_queue) * 5
    )

    return {
        "total_patients": total_patients,
        "waiting_patients": waiting_patients,
        "patients_in_consultation": consultation_patients,
        "completed_patients": completed_patients,
        "available_doctors": available_doctors,
        "busy_doctors": busy_doctors,
        "emergency_queue_size": len(emergency_queue),
        "normal_queue_size": len(normal_queue),
        "doctor_utilization": round(doctor_utilization,2),
        "average_wait_time": average_wait_time
    }