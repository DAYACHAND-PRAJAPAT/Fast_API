from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name Of the patient', description='Give the name of the patient in less than 50 characters', examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt = 0, lt = 120)
    weight: Annotated[float, Field(gt = 0, strict=True)]
    married: Annotated[bool, Field(default=None)]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):

        print(patient.name)
        print(patient.email)
        print(patient.age)
        print(patient.linkedin_url)
        print(patient.weight)
        print(patient.married)
        print(patient.allergies)
        print(patient.contact_details)
        print("Patient inserted Successfully!")


patient_info = {'name': 'nitish', 'email': 'abc@gmail.com', 'linkedin_url': 'https://www.linkedin.com/in/dayachand-prajapat-m' ,'age': 30, 'weight': 75.2, 'contact_details': {'phone': '37382993'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)