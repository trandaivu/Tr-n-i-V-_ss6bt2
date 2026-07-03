from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Student(BaseModel):
    code: str 
    name: str = Field( min_length=1)
    email: str = Field( min_length=1)
    age: int = Field(gt=0)

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

@app.post("/students")
def create_student(student: Student):
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_student = {"id": len(students) + 1, **student.model_dump()}
    students.append(new_student)
    return new_student


@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"].lower()
            or keyword in s["code"].lower()
            or keyword in s["email"].lower()
        ]

    if min_age:
        result = [s for s in result if s["age"] >= min_age]

    if max_age:
        result = [s for s in result if s["age"] <= max_age]

    return result


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    for s in students:
        if s["id"] == student_id:

            for other in students:
                if other["id"] != student_id and other["code"] == student.code:
                    raise HTTPException(status_code=400, detail="Code already exists")

            s.update(student.model_dump())
            return s

    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Deleted"}

    raise HTTPException(status_code=404, detail="Student not found")