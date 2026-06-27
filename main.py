from fastapi import FastAPI

app = FastAPI(title="Quản lý sinh viên - Rikkei Education")

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# 2. Xây dựng API Endpoint theo đúng nghiệp vụ
@app.get("/students/active", tags=["Sinh Viên"], summary="Lấy danh sách sinh viên đang học")
def get_active_students():
    active_students = [student for student in students if student["status"] == "active"]
    
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }