from fastapi import APIRouter

from app.storage import (
    patient_registry,
    doctor_registry,
    normal_queue,
    emergency_queue,
)

router = APIRouter()

@router.get("/analytics")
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