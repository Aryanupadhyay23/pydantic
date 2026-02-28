from pydantic import BaseModel, EmailStr, ValidationError, model_validator, computed_field
from typing import List, Dict

from sqlalchemy import values

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_info: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        height_in_meters = self.height / 100
        bmi = self.weight / (height_in_meters ** 2)
        return round(bmi, 2)
       
def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.bmi)
    print("inserted data successfully")

patient_info = {"name": "John Doe", "email": "john.doe@hdfc.com", "linkedin_url": "https://www.linkedin.com/in/johndoe", "age": 30, "weight": 70.5, "height": 170.0, "married": False, "allergies": ["penicillin", "nuts"], "contact_info": {"phone": "0000000000"}}
try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
except ValidationError as e:
    print("Validation error:", e)