from fastapi import FastAPI
from routes import base
from routes import data

app = FastAPI()
app.include_router(base.basre_router)
app.include_router(data.basre_router)


print("Welcome to mini-RAG!...")
