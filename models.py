from pydantic import BaseModel, Field

class Student(BaseModel):
    id : int
    name : str
    age : int
    course : str
    email : str

    age: int = Field(gt=10, lt=30, description="Age must be between 18 and 25")