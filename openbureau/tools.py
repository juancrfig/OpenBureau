"""Tool implementations and orchestration logic."""

from __future__ import annotations

import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from openbureau.types import HermesContext, ProcessResult

from openbureau.processes.colombia.dian_rut import run as run_dian_rut


# ---------------------------------------------------------------------------
# Plugin registration
# ---------------------------------------------------------------------------

def register(agent: object) -> None:
    """Register OpenBureau tools with the Hermes agent."""
    # Hook into the agent's tool registry. Exact API depends on Hermes version.
    # This is the entrypoint declared in plugin.yaml.
    pass  # TODO: wire up once Hermes plugin API is stable


# ---------------------------------------------------------------------------
# Tool handlers
# ---------------------------------------------------------------------------

async def issue_rut(params: dict, ctx: "HermesContext") -> "ProcessResult":
    """Issue the Colombian RUT via DIAN."""
    return await run_dian_rut(params, ctx)


async def get_dian_certificate(params: dict, ctx: "HermesContext") -> "ProcessResult":
    """Download a DIAN tax-status certificate."""
    # TODO: implement once DIAN certificate flow is mapped
    raise NotImplementedError("Certificate download is on the roadmap.")


# ---------------------------------------------------------------------------
# Slash commands
# ---------------------------------------------------------------------------

async def handle_rut_command(ctx: "HermesContext") -> None:
    """Handle the /rut slash command."""
    ctx.inject_message(
        "Let's issue your Colombian RUT. I'll need your full name and cédula number. "
        "Please reply with: `name: Juan Pérez, cédula: 12345678`"
    )
