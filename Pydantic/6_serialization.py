from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address


address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122030'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Daya', 'gender': 'male', 'age': 20, 'address': address1}

patient1 = Patient(**patient_dict)

temp1 = patient1.model_dump()
temp2 = patient1.model_dump_json()

print(temp1)
print(type(temp1))
print(temp2)
print(type(temp2))