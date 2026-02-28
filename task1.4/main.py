from fastapi import FastAPI
from models import User

app = FastAPI()

current_user = User(name="Ваше Имя и Фамилия", id=1)


@app.get("/")
async def root():
    return {"message": "Добро пожаловать! Перейдите на /users чтобы увидеть данные пользователя"}


@app.get("/users")
async def get_user():
    """
    Возвращает JSON с данными пользователя
    """
    return current_user

@app.post("/users")
async def create_user(user: User):
    """
    Принимает данные нового пользователя и возвращает их
    """
    return {
        "message": "Пользователь создан",
        "user": user
    }