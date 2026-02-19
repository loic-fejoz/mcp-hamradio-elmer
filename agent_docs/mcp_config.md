# MCP Configuration

## Goose Integration
Goose has a known issue where `working_dir` is ignored or deleted.

### Workaround:
Use the `--directory` flag in the `uv` arguments to point to the absolute project path.

```yaml
args:
  - run
  - --directory
  - /absolute/path/to/mcp-hamradio-elmer
  - server.py
```

## Claude Desktop
Claude Desktop supports `cwd`. Ensure it is absolute.

```json
"cwd": "/absolute/path/to/mcp-hamradio-elmer"
```

## Troubleshooting
If a client reports `schema-compilation` error, verify that no tool in `server.py` has a return type annotation.
