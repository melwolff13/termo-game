class ErroDeJogo(Exception):
    status_code = 400
    codigo = "erro_jogo"

    def __init__(self, mensagem: str):
        super().__init__(mensagem)
        self.mensagem = mensagem

class PartidaNaoEncontrada(ErroDeJogo):
    status_code, codigo = 404, "partida_nao_encontrada"

class PartidaEncerrada(ErroDeJogo):
    status_code, codigo = 409, "partida_encerrada"

class TentativaInvalida(ErroDeJogo):
    status_code, codigo = 422, "tentativa_invalida"

class SemPalavrasDisponiveis(ErroDeJogo):
    status_code, codigo = 503, "sem_palavras"