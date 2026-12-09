# Judikáty 1.2.11 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `0a0dc2e1623e0f73c4d5c2161665e4d31b0c5e54` (Omni-Legal-Products/mcp-judikaty-sk#12 and Omni-Legal-Products/mcp-judikaty-sk#13 on top of the 1.2.10 source 84b4d78, plus the Dependabot configuration of Omni-Legal-Products/mcp-judikaty-sk#10; source package version 0.2.5). Runtime manifest SHA-256 `ec2d7642a6c03dd16ab44fdce68863fab72f61b6c6032ab2cf165f585f5599ea`.

- **Dependencies:** patch releases from the first Dependabot version-update run. Runtime: `@modelcontextprotocol/sdk` 1.32.1 → 1.32.2 and `zod` 4.6.6 → 4.6.7. Build only, not bundled: `@types/node` 25.4.0 → 25.9.12 and `tsx` 4.23.1 → 4.23.15. No code, tool names or schemas change. Major updates proposed in the same run (`undici` 8, TypeScript 7) are not included.
- **What the bundle carries:** `THIRD_PARTY_NOTICES.md` changes only by the SDK and zod version lines.
- **Packaging:** rebuilt from the pinned commit with `scripts/package_runtime.py` (Node 26.13.1, esbuild from the source build's lockfile). The bundle grows from 2,719,565 to 2,719,862 bytes.
- **Source checks (packager):** `npm ci`, `npm run build` and `npm test` with 936 tests (923 passed, 0 failed, 13 live tests skipped).
- **Reviewed digest:** renewed in `scripts/validate.py` for the bundle and the notices after comparing the scan hits with the 1.2.10 bundle. URL matches (118 matches, 96 distinct) and hostname candidates (6,608 distinct) are identical.
- **Catalog checks:** `scripts/validate.py`, `claude plugin validate --strict .`, `tests/test_runtime_policy.mjs` and the instruction mirror passed. Python tests: 78 run, 1 failure, 4 skipped. The failure, `test_cold_start_reports_missing_npm`, is the same baseline failure recorded for 1.2.10: the packager's local Node build links a shared `libnode` that the test's copied `node` binary cannot load.
- **Packaged runtime smoke (launcher CLI, fresh `LAWOSS_STATE_DIR` and `LAWOSS_CACHE_DIR`, 2026-11-29):** `doctor` reported commit 0a0dc2e1, and the MCP server over stdio answered `initialize` (version 0.2.5) and listed 24 tools.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.2.10.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not legal correctness.
