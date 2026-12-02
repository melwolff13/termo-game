from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from app.routers import partidas
from app.routers import estatisticas

app = FastAPI()

origens = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")

app.add_middleware(CORSMiddleware, allow_origins=origens, allow_methods=["*"], allow_headers=["*"])

app.include_router(partidas.router)
app.include_router(estatisticas.router)
