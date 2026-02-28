from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Feedback(BaseModel):
    name: str
    message: str


feedback_storage: List[Feedback] = []


@app.get("/")
async def root():
    return {
        "message": "Сервер отзывов работает. Используйте POST /feedback для отправки отзыва"
    }


@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    """
    Принимает отзыв от пользователя и сохраняет его
    """
    feedback_storage.append(feedback)
    
    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }


@app.get("/feedback")
async def get_all_feedback():
    """
    Возвращает все полученные отзывы
    """
    return {
        "total": len(feedback_storage),
        "feedbacks": feedback_storage
    }


@app.get("/feedback/{name}")
async def get_feedback_by_name(name: str):
    """
    Возвращает все отзывы конкретного пользователя
    """
    user_feedbacks = [f for f in feedback_storage if f.name.lower() == name.lower()]
    
    return {
        "name": name,
        "total": len(user_feedbacks),
        "feedbacks": user_feedbacks
    }