//app.jsx

import { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [name, setName] = useState("");
  const [age, setAge] = useState("");
  const [priority, setPriority] = useState("normal");
  const [registeredPatient, setRegisteredPatient] = useState(null);
  const [queueData, setQueueData] = useState({
  emergency_queue: [],
  normal_queue: [],
  });
  const [analytics, setAnalytics] = useState({
  total_patients: 0,
  waiting_patients: 0,
  completed_patients: 0,
  busy_doctors: 0,
  });
  const [doctors, setDoctors] = useState({});
  const [patients, setPatients] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");
  const handleSubmit = async (e) => {
    
  e.preventDefault();

  const patientData = {
    name,
    age: Number(age),
    priority,
  };

  try {
    const response = await axios.post(
      "http://127.0.0.1:8000/patients",
      patientData
    );

    console.log(response.data);

    setRegisteredPatient(response.data);

    await fetchQueue();
    await fetchAnalytics();
    await fetchPatients();

    setName("");
    setAge("");
    setPriority("normal");

  } catch (error) {
    console.error(error);

    alert("Registration Failed");
  }
};
const fetchQueue = async () => {
  try {
    const response = await axios.get(
      "http://127.0.0.1:8000/queue"
    );

    setQueueData(response.data);

  } catch (error) {
    console.error(error);
  }
};

const fetchAnalytics = async () => {
  try {
    const response = await axios.get(
      "http://127.0.0.1:8000/analytics"
    );

    console.log(response.data);
    setAnalytics(response.data);

  } catch (error) {
    console.error(error);
  }
};

const fetchDoctors = async () => {
  try {
    const response = await axios.get(
      "http://127.0.0.1:8000/doctors"
    );

    setDoctors(response.data);

  } catch (error) {
    console.error(error);
  }
};

const fetchPatients = async () => {
  try {

    const response = await axios.get(
      "http://127.0.0.1:8000/patients"
    );

    setPatients(response.data);

  } catch (error) {
    console.error(error);
  }
};

const assignNextPatient = async (doctorId) => {
  try {

    await axios.post(
      `http://127.0.0.1:8000/doctors/${doctorId}/next`
    );

    await fetchQueue();
    await fetchAnalytics();
    await fetchDoctors();
    await fetchPatients();

  } catch (error) {

    console.error(error);

    alert(
      error.response?.data?.detail ||
      "Assignment Failed"
    );
  }
};

const completeConsultation = async (patientId) => {
  try {

    await axios.post(
      `http://127.0.0.1:8000/consultations/complete/${patientId}`
    );

    await fetchQueue();
    await fetchAnalytics();
    await fetchDoctors();
    await fetchPatients();

  } catch (error) {

    console.error(error);

    alert(
      error.response?.data?.detail ||
      "Completion Failed"
    );
  }
};

useEffect(() => {
  fetchQueue();
  fetchAnalytics();
  fetchDoctors();
  fetchPatients();
}, []);

  return (
    <div className="app-container">
      <h1 className="page-title">
        Clinic Queue Management System
      </h1>

      <h2>Register Patient</h2>

      <form onSubmit={handleSubmit}>
        <div>
          <label>Name</label>
          <br />
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
          />
        </div>

        <br />

        <div>
          <label>Age</label>
          <br />
          <input
            type="number"
            value={age}
            onChange={(e) => setAge(e.target.value)}
          />
        </div>

        <br />

        <div>
          <label>Priority</label>
          <br />
          <select
            value={priority}
            onChange={(e) => setPriority(e.target.value)}
          >
            <option value="normal">normal</option>
            <option value="emergency">emergency</option>
          </select>
        </div>

        <br />

        <button type="submit">
          Register Patient
        </button>
      </form>

      <hr />
      {/* <h2>Analytics Dashboard</h2>

      <div style={{
        display: "flex",
        gap: "20px",
        justifyContent: "center",
        marginBottom: "30px"
      }}>

        <div>
          <h3>Total Patients</h3>
          <p>{analytics.total_patients}</p>
        </div>

        <div>
          <h3>Waiting</h3>
          <p>{analytics.waiting_patients}</p>
        </div>

        <div>
          <h3>Completed</h3>
          <p>{analytics.completed_patients}</p>
        </div>

        <div>
          <h3>Busy Doctors</h3>
          <p>{analytics.busy_doctors}</p>
        </div>

      </div> */}
      <div className="analytics-grid">

      <div className="analytics-card">
        <h3>Total Patients</h3>
        <p>{analytics.total_patients}</p>
      </div>

      <div className="analytics-card">
        <h3>Waiting</h3>
        <p>{analytics.waiting_patients}</p>
      </div>

      <div className="analytics-card">
        <h3>Completed</h3>
        <p>{analytics.completed_patients}</p>
      </div>

      <div className="analytics-card">
        <h3>Busy Doctors</h3>
        <p>{analytics.busy_doctors}</p>
      </div>

      <div className="analytics-card">
        <h3>Utilization</h3>
        <p>
          {analytics.doctor_utilization}%
        </p>
      </div>

      <div className="analytics-card">
        <h3>Avg Wait</h3>
        <p>
          {analytics.average_wait_time} min
        </p>
      </div>

    </div>
      {/* <h2>Queue Dashboard</h2>

    <div>
      <h3>Emergency Queue</h3>

      {queueData.emergency_queue.length === 0 ? (
        <p>No emergency patients</p>
      ) : (
        queueData.emergency_queue.map((patientId) => (
          <p key={patientId}>{patientId}</p>
        ))
      )}
    </div>

    <hr />

    <div>
      <h3>Normal Queue</h3>

      {queueData.normal_queue.length === 0 ? (
        <p>No normal patients</p>
      ) : (
        queueData.normal_queue.map((patientId) => (
          <p key={patientId}>{patientId}</p>
        ))
      )}
    </div>

  <hr /> */}
  <div className="dashboard-grid">

    <div className="section-card">
      <h2 className="section-title">
        Emergency Queue
      </h2>

      {
        queueData.emergency_queue.length === 0
        ? <p>No emergency patients</p>
        : queueData.emergency_queue.map((patientId) => (
            <div
              className="queue-item"
              key={patientId}
            >
              {patientId}
            </div>
          ))
      }
    </div>

    <div className="section-card">
      <h2 className="section-title">
        Normal Queue
      </h2>

      {
        queueData.normal_queue.length === 0
        ? <p>No normal patients</p>
        : queueData.normal_queue.map((patientId) => (
            <div
              className="queue-item"
              key={patientId}
            >
              {patientId}
            </div>
          ))
      }
    </div>

  </div>

  {/* <h2>Doctor Status</h2>
      <p>Doctors loaded: {Object.keys(doctors).length}</p>
  <div className="dashboard-grid">

    {
      Object.values(doctors).map((doctor) => (

        <div
          className="doctor-card"
          key={doctor.doctor_id}
        >

          <h3>{doctor.name}</h3>

          <p
            className={
              doctor.status === "available"
                ? "available"
                : "busy"
            }
          >
            {
              doctor.status === "available"
                ? "🟢 Available"
                : "🔴 Busy"
            }
          </p>

          <p>
            Current Patient:
            {" "}
            {doctor.current_patient || "None"}
          </p>
          {
            doctor.current_patient && (
              <button
                onClick={() =>
                  completeConsultation(
                    doctor.current_patient
                  )
                }
              >
                Complete Consultation
              </button>
            )
          }
        {
          doctor.status === "available" && (
            <button
              onClick={() =>
                assignNextPatient(
                  doctor.doctor_id
                )
              }
            >
              Take Next Patient
            </button>
          )
        }
        </div>

      ))
    }

  </div> */}
  <h2>Doctor Status</h2>

<div className="dashboard-grid">
  {Object.keys(doctors).length === 0 ? (
    <p style={{ textAlign: "center", gridColumn: "1 / -1" }}>
      ⚠️ No doctor data received from server. Check backend connection or browser console.
    </p>
  ) : (
    Object.values(doctors).map((doctor) => (
      <div className="doctor-card" key={doctor.doctor_id}>
        <h3>{doctor.name}</h3>
        <p className={doctor.status === "available" ? "available" : "busy"}>
          {doctor.status === "available" ? "🟢 Available" : "🔴 Busy"}
        </p>
        <p>
          Current Patient: {doctor.current_patient || "None"}
        </p>
        
        {doctor.current_patient && (
          <button onClick={() => completeConsultation(doctor.current_patient)}>
            Complete Consultation
          </button>
        )}
        
        {doctor.status === "available" && (
          <button onClick={() => assignNextPatient(doctor.doctor_id)}>
            Take Next Patient
          </button>
        )}
      </div>
    ))
  )}
</div>
      <h2>Patient History</h2>
    <input
      type="text"
      placeholder="Search Patient ID or Name"
      value={searchTerm}
      onChange={(e) => setSearchTerm(e.target.value)}
    />
    <table>

      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Priority</th>
          <th>Status</th>
        </tr>
      </thead>

      <tbody>

        {
          patients
          .filter((patient) =>
            patient.patient_id
              .toLowerCase()
              .includes(searchTerm.toLowerCase()) ||

            patient.name
              .toLowerCase()
              .includes(searchTerm.toLowerCase())
          )
          .map((patient) => (

            <tr key={patient.patient_id}>

              <td>
                {patient.patient_id}
              </td>

              <td>
                {patient.name}
              </td>

              <td>
                {patient.priority}
              </td>

              <td>

                {
                  patient.status === "waiting" &&
                  "🟡 Waiting"
                }

                {
                  patient.status === "in_consultation" &&
                  "🔵 In Consultation"
                }

                {
                  patient.status === "completed" &&
                  "🟢 Completed"
                }

              </td>

            </tr>

          ))
        }

      </tbody>

    </table>
      {registeredPatient && (
  <div>
    <h3>Patient Registered Successfully</h3>

    <p>
      <strong>Patient ID:</strong>{" "}
      {registeredPatient.patient_id}
    </p>

    <p>
      <strong>Token:</strong>{" "}
      {registeredPatient.token}
    </p>

    <p>
      <strong>Name:</strong>{" "}
      {registeredPatient.name}
    </p>

    <p>
      <strong>Priority:</strong>{" "}
      {registeredPatient.priority}
    </p>
  </div>
)}
      {/* <h3>Current Form State</h3>

      <p>Name: {name}</p>
      <p>Age: {age}</p>
      <p>Priority: {priority}</p> */}
    </div>
  );
}

export default App;