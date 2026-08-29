import time

from fastapi import APIRouter

from app.state import state

router = APIRouter(tags=["indicators"])


@router.get("/api/indicators")
async def indicators() -> dict:
    return {
        "usage": {
            "total_conversations": 128,
            "total_messages": 1543,
            "avg_response_time_ms": 850,
            "tokens_used": 98234,
        },
        "realtime": {
            "stream_requests": state.stream_requests,
            "lines_streamed": state.lines_streamed,
        },
        "system": {
            "status": "online",
            "uptime_seconds": int(time.time() - state.started_at),
            "model": "gpt-4o-mini",
        },
    }
