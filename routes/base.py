from fastapi import APIRouter,FastAPI


basre_router = APIRouter()

@basre_router.get("/")
async def welcome():
    return {"message": "Welcome to mini-RAG!..."}

