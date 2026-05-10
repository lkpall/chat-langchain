from collections.abc import AsyncIterable

from time import sleep

from fastapi import FastAPI
from fastapi.responses import StreamingResponse


app = FastAPI()

message = """
    Olá Matheus! Tudo bem?
    Aqui é um exemplo de como funciona o stream de um chat
    Sua filha é muito linda, Marina é um nome muito lindo!
    Sua esposa também é uma mulher muito bonita!
    Eu sou um agente especialista.
    Pra falar a verdade ainda estou definindo no que vou ser especialista.
    Mas a ideia é que eu consiga te ajudar a fazer determinadas tarefas, OK?!
    Me conte um pouco mais sobre você. Como posso te ajudar?
"""

@app.get("/api/stream", response_class=StreamingResponse)
async def stream_message() -> AsyncIterable[str]:
    for line in message.splitlines():
        sleep(1)
        yield line
