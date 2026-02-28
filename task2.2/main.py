from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, validator
from typing import List, Optional
import re

app = FastAPI()

BAD_WORDS = ["кринж", "рофл", "вайб"]


class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение от 10 до 500 символов")
    
    @validator('message')
    def check_bad_words(cls, v):
        message_lower = v.lower()
        
        for bad_word in BAD_WORDS:
            pattern = r'\b' + re.escape(bad_word) + r'\b'
            if re.search(pattern, message_lower):
                raise ValueError(f"Использование недопустимых слов: '{bad_word}'")
        
        return v

feedback_storage: List[Feedback] = []


@app.get("/")
async def root():
    return {
        "message": "Сервер отзывов с валидацией. Используйте POST /feedback для отправки отзыва",
        "requirements": {
            "name": "от 2 до 50 символов",
            "message": "от 10 до 500 символов, запрещены слова: кринж, рофл, вайб"
        }
    }


@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    """
    Принимает отзыв с валидацией и сохраняет его
    """
    feedback_storage.append(feedback)
    
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }


@app.get("/feedback")
async def get_all_feedback():
    """
    Возвращает все сохранённые отзывы
    """
    return {
        "total": len(feedback_storage),
        "feedbacks": feedback_storage
    }


@app.get("/feedback/{name}")
async def get_feedback_by_name(name: str):
    """
    Возвращает отзывы конкретного пользователя
    """
    user_feedbacks = [f for f in feedback_storage if f.name.lower() == name.lower()]
    
    return {
        "name": name,
        "total": len(user_feedbacks),
        "feedbacks": user_feedbacks
    }