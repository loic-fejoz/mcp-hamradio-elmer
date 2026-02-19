# Architecture: Elmer-RF

## Hub-and-Spoke Documentation
This project uses the Hub-and-Spoke pattern:
- **Hub:** [AGENTS.md](../AGENTS.md) (Routing)
- **Spokes:** `agent_docs/*.md` (Specific depth)

## Core Logic Split
To ensure reliability and testability, the project is split:
1. **[logic.py](../logic.py):** Pure Python functions for all RF math. No MCP dependencies here. This is where unit tests target.
2. **[diagrams.py](../diagrams.py):** ASCII art schematic generators for electronic circuits.
3. **[server.py](../server.py):** MCP Tool definitions. These are wrappers that call the logic functions. This file handles LLM socratic prompts and MCP resources.

## Dependency Management
This project strictly uses `uv`. 
- Use `uv sync` to manage the virtualenv.
- Use `uv run` for all execution to ensure the project environment is utilized.
