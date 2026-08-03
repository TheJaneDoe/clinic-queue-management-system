from threading import Lock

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
        "current_patient": None,
    },
    "D002": {
        "doctor_id": "D002",
        "name": "Dr. Patel",
        "status": "available",
        "current_patient": None,
    },
}