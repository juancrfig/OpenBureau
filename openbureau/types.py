"""Shared type definitions for the OpenBureau plugin."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ProcessResult:
    """Result of a completed bureaucratic process."""

    success: bool
    message: str = ""
    artifact: str | None = None  # path to generated document/certificate
    details: dict[str, Any] | None = None


class HermesContext:
    """Stub context object provided by the Hermes agent during tool execution.

    The real implementation is supplied by the host agent. This stub exists so
    process modules can be type-checked independently.
    """

    def inject_message(self, text: str) -> None:
        """Pause execution and send a message to the user."""
        raise NotImplementedError("HermesContext is a stub — use the real agent context.")

    def get_user_response(self) -> str:
        """Blocking wait for the user's reply after an injected message."""
        raise NotImplementedError("HermesContext is a stub — use the real agent context.")
