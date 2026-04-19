# OpenBureau 🪽

> *"Bureaucracy was never supposed to be a privilege for those patient and tech-savvy enough to navigate it."*

**OpenBureau** is an open-source Hermes Agent plugin that automates government and civic processes on behalf of the user. You describe what you need in plain language. The agent navigates the websites, fills the forms, handles the confusing steps — only pausing when something genuinely requires a human: a biometric verification, a physical signature, a document only you can provide. Then it continues.

Built for the **Nous Research × Kimi Hackathon — May 2026**.

---

## How It Works

```
User:   "Hermes, issue my RUT in Colombia."

Hermes: navigates to DIAN → creates session → fills personal data
        → reaches identity verification step

Hermes: "I need a photo of your cédula to continue. Please send it."

User:   [sends photo]

Hermes: resumes → completes biometric step → downloads certificate

Hermes: "Done. Your RUT has been issued. Here is your certificate."
```

No learning the system. No memorizing steps. No fighting the interface. Just tell Hermes what you need.

---

## Why This Is Not RPA

Robotic Process Automation (RPA) has existed for decades — rigid scripts that cost tens of thousands of dollars, require weeks of configuration per process, and break the moment a website changes a button.

OpenBureau is not RPA.

| | RPA | OpenBureau |
|---|---|---|
| Approach | Pre-programmed scripts | Reads and understands pages like a human |
| Resilience | Breaks when UI changes | Adapts in real time |
| Cost | Enterprise-only | Free, open source |
| Context | Blind | Reasons through unexpected situations |
| Edge cases | Crashes | Asks for help when needed |

---

## Tech Stack

### AI & Agent Layer
- **Hermes Agent (NousResearch)** — the host agent. OpenBureau is a native Hermes plugin, meaning all tools appear as first-class capabilities inside the agent. The Hermes model handles tool-calling, multi-step planning, and the human-in-the-loop interruption logic.
- **Kimi by Moonshot** — the underlying model powering Hermes. Provides the long-context reasoning needed to navigate complex, multi-step government workflows.

### Browser Automation
- **[browser-use](https://github.com/browser-use/browser-use)** — open-source web agent library (50k+ GitHub stars). Gives Hermes control over a real Chromium instance: navigating pages, clicking buttons, filling forms, reading dynamic content — exactly as a human would. Handles JavaScript-heavy government portals, session state, and dynamic DOM changes.

### Document Handling
- **PyMuPDF / pdfplumber** — reads and extracts data from identity documents (cédula, passport) sent by the user. Extracted data is fed back into the browser agent to auto-fill form fields accurately.
- **ReportLab / python-docx** — generates confirmation documents and certificate files upon process completion.

### Infrastructure
- **Python 3.12+**
- **asyncio + aiohttp** — async execution so browser sessions don't block the agent
- **Playwright (Chromium, headless)** — the browser engine used by browser-use under the hood
- **Docker** — optional containerized execution for isolated, reproducible browser sessions

### Plugin System

OpenBureau is a **Hermes general plugin**. It registers native tools, hooks, and slash commands directly into the agent. No external server. No ports. No separate process to manage.

```
~/.hermes/plugins/openbureau/
├── plugin.yaml              # plugin metadata, version, description
├── __init__.py              # register() — wires tools, hooks, commands into Hermes
├── schemas.py               # tool definitions the LLM sees
├── tools.py                 # orchestrator: browser-use sessions + interruption logic
└── processes/
    ├── colombia/
    │   └── dian_rut.py      # Issue RUT via DIAN — hackathon demo
    └── argentina/
        └── afip_cuit.py     # community contribution example
```

---

## Registered Tools

Once installed, these tools are available natively inside Hermes:

| Tool | Description |
|---|---|
| `issue_rut` | Issues the Colombian RUT via DIAN |
| `get_dian_certificate` | Downloads tax status certificates from DIAN |
| `register_business` | Registers a business via RUES / Cámara de Comercio *(roadmap)* |

Slash commands:
- `/rut` — quick shortcut to start the RUT issuance flow

---

## Human-in-the-Loop Design

Hermes only interrupts when it must. The plugin uses `ctx.inject_message()` to pause the browser session and surface a question directly inside the Hermes conversation:

```python
async def handle_issue_rut(params, ctx):
    agent = BrowserAgent(
        task="Issue RUT at DIAN using provided credentials",
        llm=kimi_client,
    )

    result = await agent.run_until_interrupt()

    if result.needs_document:
        ctx.inject_message(
            "I reached the identity verification step. "
            "Please send a photo of your cédula to continue."
        )
        # agent is idle — waits for user response inside Hermes conversation
        # Hermes calls the tool again with the document once user replies
```

The user never leaves the Hermes conversation. No external bot, no new tab, no instructions to follow manually — just a message and a response.

---

## Security Model

- **Zero credential retention** — credentials are held in memory for the duration of the process only, then discarded. Nothing written to disk, no database, no logging of sensitive fields.
- **Local execution** — the browser session runs on the user's own machine. Credentials never leave their device.
- **Full transparency** — every action the agent takes is logged and visible to the user inside Hermes. You can see exactly what page it's on, what it filled, what it submitted.
- **User authorization** — the plugin acts only with explicit user instruction. Nothing runs autonomously in the background.

> **Legal note:** OpenBureau is an open-source tool. Users run it themselves, on their own machines, on their own accounts. The user is the actor — this tool is the interface. No intermediary relationship is created.

---

## Privacy & Local Models

For users with privacy concerns, OpenBureau supports local model execution:

```bash
hermes --model ollama/hermes3 
```

With a local model, the entire pipeline — agent reasoning, tool calls, browser automation — runs on the user's hardware. No data leaves the machine at any point.

---

## Installation

```bash
hermes plugins install openbureau
```

Enable it in the Hermes plugin manager:

```bash
hermes plugins
# → SPACE to toggle on openbureau
```

Set required environment variables if needed:

```bash
export OPENBUREAU_BROWSER=chromium   # chromium | firefox
export OPENBUREAU_HEADLESS=false     # false = watch it work, true = silent
```

---

## Supported Processes

### 🇨🇴 Colombia
| Process | Status | Notes |
|---|---|---|
| RUT issuance (DIAN) | ✅ Implemented | Hackathon demo |
| Tax status certificate (DIAN) | 🔧 In progress | |
| Business registration (RUES) | 📋 Roadmap | |
| Sisben enrollment | 📋 Roadmap | |

### 🇦🇷 Argentina
| Process | Status |
|---|---|
| CUIT registration (AFIP) | 📋 Community wanted |

### 🇲🇽 México
| Process | Status |
|---|---|
| RFC registration (SAT) | 📋 Community wanted |

---

## Contributing

Want to add a process for your country? **Open a PR.**

The structure is simple:

```
processes/
└── your_country_code/
    └── process_name.py    # browser-use logic for one government process
```

Each process file exports a single async function:

```python
async def run(params: dict, ctx: HermesContext) -> ProcessResult:
    # browser-use logic here
    # ctx.inject_message() for human-in-the-loop steps
    # return ProcessResult(success=True, artifact=certificate_path)
```

That's it. The plugin loader picks it up automatically. No core changes needed.

---

## Roadmap

### Hackathon Scope (May 3, 2026)
- [x] Hermes plugin architecture
- [x] browser-use integration
- [x] Human-in-the-loop via `ctx.inject_message()`
- [ ] RUT issuance end-to-end demo (DIAN Colombia)
- [ ] Certificate download + delivery inside Hermes conversation

### Post-Hackathon
- Additional Colombian processes (RUES, Cámara de Comercio, Sisben)
- Multi-country process library
- `hermes plugins install openbureau` one-command install via PyPI
- Process recorder: watch Hermes learn a new process by observing a human do it once

---

## Philosophy

**Hermes only interrupts when it must.**
The value of a good delegate is handling as much as possible before coming back to you.

**Hermes is transparent.**
Every action is visible. You are always in control.

**Hermes is your delegate, not your replacement.**
It acts with your explicit authorization, on your behalf. Everything it does is something you could do yourself — it simply does it so you don't have to.

**Hermes knows its limits.**
If a process requires in-person presence, a notary, or something beyond digital automation, it tells you clearly and explains exactly what you need to do next.

---

*OpenBureau — built for the Nous Research × Kimi Hackathon, May 2026*
*A growing library of civic automation tools for Hermes Agent. Want to add a process for your country? Open a PR.*
