from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]


    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height**2), 2)
        return bmi



def insert_patient_data(patient: Patient):

        print(patient.name)
        print(patient.email)
        print(patient.age)
        print(patient.weight)
        print(patient.height)
        print('BMI', patient.bmi)
        print(patient.married)
        print(patient.allergies)
        print(patient.contact_details)
        print("Patient inserted Successfully!")


patient_info = {'name': 'nitish', 'email': 'abc@hdfc.com', 'age': 65, 'weight': 75.2, 'height': 1.75, 'married': True, 'allergies':['Dust', 'Sunlight'],'contact_details': {'phone': '37382993', 'emergency':'89865467'}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)