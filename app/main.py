from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, create_engine
import os
from app.routes import users
from app.core.config import settings  # import settings from config

app = FastAPI(title=settings.PROJECT_NAME)
app.include_router(users.router)

# Allow frontend to access the api
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database engine
engine = create_engine(settings.DATABASE_URL or "sqlite:///./test.db", echo=True)

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}
