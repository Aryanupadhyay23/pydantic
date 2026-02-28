from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin_code: str       

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {"city": "New York", "state": "NY", "pin_code": "10001"}
address1 = Address(**address_dict)
patient_info = {"name": "John Doe", "age": 30, "address": address1}
patient1 = Patient(**patient_info)

temp = patient1.model_dump(exclude_unset=True)
print(temp)
print(type(temp))