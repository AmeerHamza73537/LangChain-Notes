from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5, description='A decimal value')
new_student = {'name': 'hamza', 'email': 'abc@gmail.com', 'cgpa': 5}
student = Student(**new_student)
print(student)
print(type(student))

student_dict = dict(student)
print(student_dict['age'])
student_json = student.model_dump_json()

#Default Values ---
# class Student(BaseModel):
#     name: str = 'hamza'

# Ab agr hum new_Student mein kuch na likhein or wese baaki as it is code chal dein tu name hamza he aye ga basically by default value hum ne osey ek provide krdi na

# Optional Fields ---

# Coerce --- 
# Another thing is keh yeh khud se smjhne ki koshish krta hai

# Builtin Validation
