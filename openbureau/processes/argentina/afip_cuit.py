"""AFIP CUIT registration process for Argentina.

Community contribution — scaffolded as an example for multi-country expansion.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from openbureau.types import HermesContext, ProcessResult


async def run(params: dict, ctx: "HermesContext") -> "ProcessResult":
    """Register or retrieve a CUIT via AFIP."""
    ctx.inject_message(
        "AFIP CUIT registration is not yet implemented. "
        "Want to contribute? See processes/argentina/afip_cuit.py"
    )
    return ProcessResult(
        success=False,
        message="AFIP CUIT registration is on the roadmap. Contributions welcome.",
    )
