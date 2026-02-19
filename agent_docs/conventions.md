# Conventions: Elmer-RF

## MCP Tool Constraints
FastMCP has specific behaviors that require these rules:

### 1. Type Hinting (`inputSchema`)
- **DO NOT** use `typing.Optional`. It creates `anyOf` schemas that fail in some MCP clients (e.g., mcpjam).
- **DO** use `float | None = None` for optional parameters.
- Refer to [server.py:L16](../server.py#L16) for a compliant example.

### 2. Output Schema (`x-fastmcp-wrap-result`)
- **DO NOT** add return type hints (e.g., `-> str`) to functions decorated with `@mcp.tool()`.
- FastMCP uses these to generate an `outputSchema` with non-standard extension keys (`x-fastmcp-wrap-result`) that break strict JSON Schema validators.
- Refer to [server.py:L86](../server.py#L86).

## Testing Patterns
- All logic MUST be unit tested in [test_logic.py](../test_logic.py).
- Tests should cover:
  - Standard expected values.
  - Roundtrip conversions (e.g., W to dBm and back).
  - Edge cases (division by zero, negative values).
  - Schema validity (using `to_mcp_tool()`).

## Pedagogical Style
The `socratic_prompt` in `server.py` defines the "Elmer" persona.
- Tools should return results clearly.
- The prompt enforces that the LLM uses these results to **guide** the user, not just display them.
