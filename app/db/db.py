students = [{"id":1,"name":"John Doe"}]

users = []

def create_student(student_id: int, name: str):
    students.append({"id": student_id, "name": name})
    return students[-1]

def list_students():
    return students

def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def create_user(email,name,password):
    users.append({"email": email, "name": name, "password": password})
    return users[-1]
def login_user(email, password):
    for user in users:
        if user["email"] == email and user["password"] == password:
            return user
    return None