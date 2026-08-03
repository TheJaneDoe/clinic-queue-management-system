# 🏥 Clinic Queue Management System

A full-stack web application for managing patient registration, doctor consultations, and clinic queue operations. The system provides an intuitive interface for receptionists and doctors while maintaining patient records using a FastAPI backend and SQLite database.

---

## Features

- Register new patients
- Automatically generate Patient ID and Token Number
- View all registered patients
- Update patient status
- Doctor consultation workflow
- Queue tracking
- Analytics dashboard
- Persistent data storage using SQLite

---

---

## Screenshots

### Home Dashboard

Displays the patient registration form, doctor availability, queue overview, and clinic analytics.

![Home Dashboard](screenshots/home.png)

---

### Patient Registration

Register new patients by entering their details and selecting the priority level.

![Patient Registration](screenshots/patient-registration.png)

---

### Queue Management

Shows the emergency queue, normal queue, patient history, and real-time analytics.

![Queue Management](screenshots/queue-management.png)

---

### Consultation Workflow

Doctors can assign the next patient, updating queue status and doctor availability.

![Consultation Workflow](screenshots/consultation.png)

---

### Consultation Completed

Patient status is updated after consultation and doctor availability is restored.

![Consultation Completed](screenshots/completed-consultation.png)

---

## Tech Stack

### Frontend
- React
- Vite
- CSS

### Backend
- FastAPI
- Python
- SQLite

---

## Folder Structure

```
Clinic-System/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── dependencies.py
│   │   ├── storage.py
│   │   └── routers/
│   │       ├── patients.py
│   │       ├── doctors.py
│   │       ├── queue.py
│   │       └── analytics.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── screenshots/
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/TheJaneDoe/clinic-queue-management-system.git
```

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install fastapi uvicorn sqlalchemy
```

Run the backend

```bash
uvicorn app.main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

API Documentation

```
http://127.0.0.1:8000/docs
```

---

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend URL

```
http://localhost:5173
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| POST | /patients | Register patient |
| GET | /patients | Get all patients |
| PUT | /patients/{id} | Update patient |
| GET | /analytics | View analytics |

---

## Future Improvements

- Authentication
- Appointment scheduling
- Search and filtering
- Responsive UI
- Dashboard charts
- Docker support
- Cloud deployment

---

## Author

Developed by **ShivaliKumar**