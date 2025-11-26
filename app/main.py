from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
import os
from app.routes import users, problems, dashboard, lessons, sandbox
from app.core.config import settings  # import settings from config
from app.database import engine
print("Database URL in use:", engine.url)  # Debug line to show which DB is being used
from app import models as _models  # ensure models are imported so SQLModel metadata is populated

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: ensure DB tables exist
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)
app.include_router(users.router)
app.include_router(problems.router)
app.include_router(dashboard.router)
app.include_router(lessons.router)
app.include_router(sandbox.router)

# Allow frontend to access the api
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://192.168.0.154:3000",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database engine: creation handled in lifespan

@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}
