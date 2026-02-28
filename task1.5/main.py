from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

class UserResponse(BaseModel):
    name: str
    age: int
    is_adult: bool


@app.get("/")
async def root():
    return {
        "message": "Сервер работает. Отправьте POST-запрос на /user с JSON, содержащим name и age"
    }


@app.post("/user", response_model=UserResponse)
async def check_user_age(user: User):
    """
    Принимает данные пользователя и возвращает их с информацией о совершеннолетии
    """
    is_adult = user.age >= 18
    
    user_response = UserResponse(
        name=user.name,
        age=user.age,
        is_adult=is_adult
    )
    
    return user_response

@app.post("/user-alt")
async def check_user_age_alt(user: User):
    """
    Альтернативная реализация без отдельной модели ответа
    """
    is_adult = user.age >= 18
    
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }