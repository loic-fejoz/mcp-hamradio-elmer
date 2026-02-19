# Elmer-RF Agent Hub

Welcome, Agent. You are assisting the development of "Elmer-RF", an MCP server designed to teach amateur radio electronics via a Socratic method like in the PS2 PAL experiment.

## Mission
Maintain and expand a robust MCP server that provides precise RF calculations while enforcing a Socratic pedagogical style.

## Tech Stack
- **Language:** Python 3.12+
- **Environment:** [uv](https://github.com/astral-sh/uv)
- **Framework:** [FastMCP](https://github.com/jlowin/fastmcp)
- **Math:** NumPy, SciPy

## Critical Commands
- **Install:** `uv sync`
- **Run:** `uv run server.py`
- **Test:** `uv run pytest test_logic.py -v` (Mandatory before PR/Done)
- **Lint:** `uv run ruff check .` (if installed)

## Documentation Index
Read these files in `agent_docs/` before acting on their respective areas:

| File | Trigger (Read if...) |
| :--- | :--- |
| [architecture.md](./agent_docs/architecture.md) | Modifying the project structure or adding new major components. |
| [conventions.md](./agent_docs/conventions.md) | Adding or modifying MCP tools, type hints, or tests. |
| [rf_math.md](f./agent_docs/rf_math.md) | Implementing new RF calculation tools or editing `logic.py`. |
| [mcp_config.md](./agent_docs/mcp_config.md) | Troubleshooting client integration (Goose, Claude, Cursor). |

---
**Requirement:** You MUST run the test suite and verify `inputSchema` validity before declaring any task complete.
