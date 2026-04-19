"""DIAN RUT issuance process for Colombia.

Hackathon demo target: end-to-end RUT issuance via the DIAN portal.

Status: scaffolded — browser-use logic needs to be mapped to the live DIAN flow.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from openbureau.types import HermesContext, ProcessResult

logger = logging.getLogger(__name__)

# DIAN portal constants
DIAN_BASE_URL = "https://www.dian.gov.co"
RUT_ISSUANCE_PATH = "/facilitacion/servicios/requisitos-para-tramites/RUT"


async def run(params: dict, ctx: "HermesContext") -> "ProcessResult":
    """Issue RUT via DIAN.

    Steps (approximate — must be validated against live DIAN UI):
      1. Navigate to DIAN RUT issuance page.
      2. Accept terms and conditions.
      3. Fill personal data (name, document type/number, birth info, etc.).
      4. If identity verification step appears, pause and ask user for cédula photo.
      5. Submit and download the provisional RUT certificate.
      6. Return certificate path to user.
    """
    full_name: str = params.get("full_name", "")
    document_number: str = params.get("document_number", "")
    document_type: str = params.get("document_type", "CC")

    if not full_name or not document_number:
        return ProcessResult(
            success=False,
            message="Missing required parameters: full_name and document_number are required.",
        )

    # ------------------------------------------------------------------
    # Phase 1: browser automation (placeholder — integrate browser-use)
    # ------------------------------------------------------------------
    try:
        from browser_use import Agent as BrowserAgent
    except ImportError:
        logger.error("browser-use is not installed. Install with: pip install browser-use")
        return ProcessResult(
            success=False,
            message="browser-use dependency is missing.",
        )

    # TODO: instantiate BrowserAgent with Kimi/Moonshot LLM backend
    # TODO: define the task prompt with all known DIAN form fields
    # TODO: handle interrupts (document upload, CAPTCHA, etc.)

    ctx.inject_message(
        f"Starting RUT issuance for {full_name} (doc: {document_type} {document_number}).\n"
        f"Navigating to {DIAN_BASE_URL}{RUT_ISSUANCE_PATH} ..."
    )

    # ------------------------------------------------------------------
    # Phase 2: human-in-the-loop for document verification
    # ------------------------------------------------------------------
    # Pseudo-code for the interrupt logic:
    #
    # agent = BrowserAgent(task=..., llm=...)
    # state = await agent.run_until_interrupt()
    #
    # if state.interrupt_reason == "document_upload":
    #     ctx.inject_message("Please send a clear photo of your cédula.")
    #     photo_path = await ctx.wait_for_file()
    #     state = await agent.resume_with_file(photo_path)
    #
    # if state.interrupt_reason == "biometric":
    #     ctx.inject_message("DIAN requires a live selfie. Please send a photo of your face.")
    #     selfie_path = await ctx.wait_for_file()
    #     state = await agent.resume_with_file(selfie_path)

    # ------------------------------------------------------------------
    # Phase 3: completion
    # ------------------------------------------------------------------
    # TODO: download certificate PDF, save to temp dir, return path

    return ProcessResult(
        success=False,
        message="DIAN RUT issuance is scaffolded but not yet implemented end-to-end.",
    )
