"""Tool schemas exposed to the Hermes LLM."""

from typing import Any


TOOL_SCHEMAS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "issue_rut",
            "description": (
                "Issues the Colombian RUT (Registro Único Tributario) via the DIAN portal. "
                "The agent will navigate the DIAN website, fill personal data, and pause "
                "if biometric verification or a document photo is required."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "full_name": {
                        "type": "string",
                        "description": "Full legal name of the applicant.",
                    },
                    "document_number": {
                        "type": "string",
                        "description": " Colombian cédula number (no dots or dashes).",
                    },
                    "document_type": {
                        "type": "string",
                        "enum": ["CC", "CE", "PA", "TI"],
                        "description": "Document type. Defaults to CC (Cédula de Ciudadanía).",
                    },
                },
                "required": ["full_name", "document_number"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_dian_certificate",
            "description": (
                "Downloads a tax-status certificate (certificado de responsabilidades fiscales) "
                "from the DIAN portal for a given RUT number."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "rut_number": {
                        "type": "string",
                        "description": "RUT number (NIT) including verification digit.",
                    },
                    "certificate_type": {
                        "type": "string",
                        "enum": ["responsabilidades", "antecedentes", "retencion"],
                        "description": "Type of certificate to download.",
                    },
                },
                "required": ["rut_number"],
            },
        },
    },
]
