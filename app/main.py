from fastapi import FastAPI
from db.db import list_students,get_student,create_student,create_user,login_user
app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/signup")
def signup(name:str, email: str,password:str):
    return create_user(email, name, password)

@app.post("/login")
def login(email: str, password: str):
    return login_user(email, password)

if __name__ == "__main__":
    print("Starting server...")
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)