from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.partida import (
    CriarPartidaRequest, PartidaResponse, EstadoPartidaResponse,
    EnviarTentativaRequest, ResultadoTentativaResponse,
)
from app.services.jogo import (
    criar_partida, consultar_partida, controlar_jogada, PartidaNaoEncontrada, TentativaInvalida, PartidaEncerrada
)

router = APIRouter(
    prefix="/partidas",
    tags=["partidas"]
)

@router.post("", response_model=PartidaResponse, status_code=201)
def post_criar_partida(body: CriarPartidaRequest, db: Session = Depends(get_db)):
    return criar_partida(body.jogador_id, db)

@router.get("/{partida_id}", response_model=EstadoPartidaResponse)
def get_partida(partida_id: int, db: Session = Depends(get_db)):
    return consultar_partida(partida_id, db)

@router.post("/{partida_id}/tentativa", response_model=ResultadoTentativaResponse)
def post_tentativa(partida_id: int, body: EnviarTentativaRequest, db: Session = Depends(get_db)):
    return controlar_jogada(partida_id, body.jogada, db)
