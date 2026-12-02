from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.middleware.cors import CORSMiddleware
import os

from app.erros import ErroDeJogo

from app.routers import partidas
from app.routers import estatisticas

app = FastAPI()

origens = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")

app.add_middleware(CORSMiddleware, allow_origins=origens, allow_methods=["*"], allow_headers=["*"])

app.include_router(partidas.router)
app.include_router(estatisticas.router)


def _erro(status: int, codigo: str, mensagem: str) -> JSONResponse:
    return JSONResponse(status_code=status,
                        content={"erro": {"codigo": codigo, "mensagem": mensagem}})

@app.exception_handler(ErroDeJogo)
async def tratar_erro_de_jogo(request: Request, exc: ErroDeJogo):
    return _erro(exc.status_code, exc.codigo, exc.mensagem)

@app.exception_handler(RequestValidationError)
async def tratar_validacao(request: Request, exc: RequestValidationError):
    return _erro(422, "requisicao_invalida", "Dados da requisição inválidos.")

@app.exception_handler(StarletteHTTPException)
async def tratar_http(request: Request, exc: StarletteHTTPException):
    return _erro(exc.status_code, "erro_http", str(exc.detail))
