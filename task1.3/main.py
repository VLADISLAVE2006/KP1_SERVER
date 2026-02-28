from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numbers(BaseModel):
    num1: float
    num2: float


@app.post("/calculate")
async def calculate_sum(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}


@app.get("/")
async def root():
    return {"message": "Сервер работает. Отправьте POST-запрос на /calculate с числами num1 и num2"}