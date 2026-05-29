from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model


def insert_patient_data(patient: Patient):

        print(patient.name)
        print(patient.email)
        print(patient.age)
        print(patient.weight)
        print(patient.contact_details)
        print("Patient inserted Successfully!")


patient_info = {'name': 'nitish', 'email': 'abc@hdfc.com', 'age': 65, 'weight': 75.2, 'contact_details': {'phone': '37382993', 'emergency':'89865467'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)