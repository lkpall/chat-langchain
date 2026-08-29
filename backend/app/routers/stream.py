import asyncio
from collections.abc import AsyncIterable

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.state import state

router = APIRouter(tags=["stream"])

MESSAGE = """
    Olá Matheus! Tudo bem?
    Aqui é um exemplo de como funciona o stream de um chat
    Sua filha é muito linda, Marina é um nome muito lindo!
    Sua esposa também é uma mulher muito bonita!
    Eu sou um agente especialista.
    Pra falar a verdade ainda estou definindo no que vou ser especialista.
    Mas a ideia é que eu consiga te ajudar a fazer determinadas tarefas, OK?!
    Me conte um pouco mais sobre você. Como posso te ajudar?
"""


@router.get("/api/stream", response_class=StreamingResponse)
async def stream_message() -> AsyncIterable[str]:
    state.stream_requests += 1
    for line in MESSAGE.splitlines():
        state.lines_streamed += 1
        await asyncio.sleep(1)
        yield line
