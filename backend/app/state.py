"""Shared application state (in-memory counters and startup timestamp)."""

import time
from dataclasses import dataclass, field


@dataclass
class AppState:
    started_at: float = field(default_factory=time.time)
    stream_requests: int = 0
    lines_streamed: int = 0
    # Mapeia session_id -> email do usuário autenticado. Em memória, sem TTL:
    # a sessão some quando o processo reinicia ou quando /api/logout a remove.
    sessions: dict[str, str] = field(default_factory=dict)


state = AppState()
