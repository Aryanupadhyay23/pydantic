from pydantic import BaseModel, ValidationError, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

"""
def insert_patient_data(name, age):

    print(name)
    print(age)
    print("inserted data successfully")

insert_patient_data("John Doe", "30")
"""

"""
def insert_patient_data(name: str, age: int):

    print(name)
    print(age)
    print("inserted data successfully")

insert_patient_data("John Doe", "30")
"""

"""
def insert_patient_data(name: str, age: int):

    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print("inserted data successfully")
    else:
        raise TypeError("Incorrect data type for name or age")

insert_patient_data("John Doe", "30")
"""
"""
def insert_patient_data(name: str, age: int):

    if type(name) == str and type(age) == int:
        if age < 0:
            raise ValueError("Age cannot be negative")
        else:
            print(name)
            print(age)
            print("inserted data successfully")
    else:
        raise TypeError("Incorrect data type for name or age")

insert_patient_data("John Doe", 20)
"""
'''
from pydantic import BaseModel, ValidationError

class Patient(BaseModel):

    name: str
    age: int

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "age": 30}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)
'''

"""
class Patient(BaseModel):

    name: str
    age: int
    weight: float 
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_info: Dict[str, str]

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "age": 30, "weight": 70.5, "married": False, "allergies": ["penicillin", "nuts"], "contact_info": {"email": "john.doe@example.com"}}
try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
    update_patient_data(patient1)
except ValidationError as e:
    print("Validation error:", e)
"""
"""
class Patient(BaseModel):

    name: str
    age: int

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "age": 30}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)
"""
"""
class Patient(BaseModel):

    name: str
    age: int
    weight: float 
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_info: Dict[str, str]

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "age": 30, "weight": 70.5, "married": False, "allergies": ["penicillin", "nuts"], "contact_info": {"email": "john.doe@example.com"}}
try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
    update_patient_data(patient1)
except ValidationError as e:
    print("Validation error:", e)
"""

class Patient(BaseModel):

    name: Annotated[str, Field(min_length=1, max_length=100, title="Name of the Patient", description="Name cannot be empty")]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    weight: Annotated[float, Field(gt=0, strict=True, description="Weight must be greater than zero")] 
    married: Annotated[bool, Field(description="Whether the patient is married or not")] = False
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=10, description="Allergies list can have a maximum of 10 items")]
    contact_info: Dict[str, str]

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("inserted data successfully")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("updated data successfully")

patient_info = {"name": "John Doe", "email": "john.doe@example.com", "linkedin_url": "https://www.linkedin.com/in/johndoe", "age": 30, "weight": 70.5, "married": False, "allergies": ["penicillin", "nuts"], "contact_info": {"phone": "0000000000"}}
try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
    update_patient_data(patient1)
except ValidationError as e:
    print("Validation error:", e)