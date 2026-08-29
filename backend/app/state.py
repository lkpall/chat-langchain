"""Shared application state (in-memory counters and startup timestamp)."""

import time
from dataclasses import dataclass, field


@dataclass
class AppState:
    started_at: float = field(default_factory=time.time)
    stream_requests: int = 0
    lines_streamed: int = 0


state = AppState()
