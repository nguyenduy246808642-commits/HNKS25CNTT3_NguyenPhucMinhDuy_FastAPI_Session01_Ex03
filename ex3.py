from fastapi import FastAPI

api = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@api.get("/students/active")
def get_students():
    list_student = []
    for std in students:
        if std['status'] == "active":
            list_student.append(std)

    if not list_student:
        return {"message": "Không có sinh viên đang học","data": []}
    
    return {"message": "Sinh viên đang học là","data": list_student}
        