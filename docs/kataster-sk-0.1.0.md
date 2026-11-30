# Kataster SK 0.1.0

The LAWOSS wrapper starts the public MIT release of kataster-mcp 0.3.1 locally. The runtime wheel and its SHA-256 are pinned in the release ledger and MCP configuration. uv resolves transitive requirements from that wheel. The shared Node release workflow does not build this Python distribution.

## Acceptance

- The upstream offline suite at commit `507f2b57f3d28bd2b66b068fedac7567a3d2e4d3` passed 210 tests.
- The catalog unit suite ran 79 tests (one platform-specific skip). The three Node policy tests, catalog validator, instruction mirror and strict Claude catalog/plugin validators passed.
- An isolated Codex profile installed `kataster-sk@lawoss` version 0.1.0 from the candidate marketplace. Starting the installed manifest with an empty uv cache negotiated MCP, listed 11 tools and returned server version 0.3.1 from `kataster_status`.
- A separate LAWOSS profile imported the candidate plugin, installed its skill and connector, and executed `kataster_status` in the native engine. The check used no cadastral portal queries.
- To repeat the cold start from the catalog or an installed plugin directory, run `uv run --no-project --python 3.13 scripts/smoke_kataster.py [plugin-directory]`. The probe uses a temporary cache and checks the installed server via stdio. CI runs this check on Linux, macOS and Windows.
- For a new release, check the public tag and wheel against the upstream source, run the upstream offline tests and update the release ledger, launcher, smoke version and plugin manifests together. Regenerate the Claude catalog and repeat the clean installation.

## Sources

- [Public upstream release and attribution](https://github.com/braklo/kataster-mcp/tree/507f2b57f3d28bd2b66b068fedac7567a3d2e4d3)
- [uv installation from Astral](https://github.com/astral-sh/uv#installation)
