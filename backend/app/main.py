from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"message": "Hello, World!"}

@app.get("/sobre")
def sobre():
    return {
        "projeto": "backend",
        "versão": 1.0
    }

@app.get("/usuarios")
def usuarios():
    return [
        {"id": 1, "usuario": "Alice"},
        {"id": 2, "usuario": "Bob"},
        {"id": 3, "usuario": "Charlie"}
    ]