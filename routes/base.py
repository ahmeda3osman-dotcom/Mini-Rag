from fastapi import APIRouter,FastAPI, Depends
from helpers.config import get_settings, Settings

basre_router = APIRouter()

@basre_router.get("/")
async def welcome():
    app_settings = get_settings()

    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION
    app_key = app_settings.OPENAI_API_KEY

    return {
    "message": "Welcome to mini-RAG!...",
    "app_name": app_name,
    "app_version": app_version,   
    "app_key": app_key
    }

