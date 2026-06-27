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
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── clinic.db
│
└── frontend/
    ├── src/
    ├── public/
    └── package.json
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
uvicorn main:app --reload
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