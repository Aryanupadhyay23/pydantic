from pydantic import BaseModel, EmailStr, ValidationError, model_validator
from typing import List, Dict

from sqlalchemy import values

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_info: Dict[str, str]

    @model_validator(mode = 'after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency_contact' not in self.contact_info:
            raise ValueError("Emergency contact is required for patients above 60 years old")
        return self
       
def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "email": "john.doe@hdfc.com", "linkedin_url": "https://www.linkedin.com/in/johndoe", "age": 30, "weight": 70.5, "married": False, "allergies": ["penicillin", "nuts"], "contact_info": {"phone": "0000000000"}}
try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
    update_patient_data(patient1)
except ValidationError as e:
    print("Validation error:", e)