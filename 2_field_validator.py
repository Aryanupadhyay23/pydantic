from pydantic import BaseModel, EmailStr, ValidationError , Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_info: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ["hdfc.com", "icici.com"]
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")
        return value
    
    @field_validator('name', mode = 'after')
    @classmethod
    def name_transformer(cls, value):
        return value.upper()
    
    @field_validator('age', mode = 'after')
    @classmethod
    def age_validator(cls, value):
        if not (0 < value < 100):
            raise ValueError("Age should be between 0 and 100")
        return value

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

