import asyncio
import time
from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

started_at = time.time()

stream_requests = 0
lines_streamed = 0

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
    global stream_requests, lines_streamed

    stream_requests += 1
    for line in message.splitlines():
        lines_streamed += 1
        await asyncio.sleep(1)
        yield line


@app.get("/api/indicators")
async def indicators() -> dict:
    return {
        "usage": {
            "total_conversations": 128,
            "total_messages": 1543,
            "avg_response_time_ms": 850,
            "tokens_used": 98234,
        },
        "realtime": {
            "stream_requests": stream_requests,
            "lines_streamed": lines_streamed,
        },
        "system": {
            "status": "online",
            "uptime_seconds": int(time.time() - started_at),
            "model": "gpt-4o-mini",
        },
    }
