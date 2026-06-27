from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(String, unique=True)
    token = Column(Integer)

    name = Column(String)
    age = Column(Integer)

    priority = Column(String)
    status = Column(String)