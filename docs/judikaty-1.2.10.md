# Judikáty 1.2.10 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `84b4d782d549c92a0aecced2244626fe5c25b4a7` (Omni-Legal-Products/mcp-judikaty-sk#9 on top of 2438c9c; source package version 0.2.5). Runtime manifest SHA-256 `66bc3fdbae6e7bca4665c15c0374ecfe29ed7f12fb2873d76e92903fd19c4caa`.

- **Dependencies:** the source's `npm audit --omit=dev` reported 13 advisories (1 critical, 5 high, 7 moderate). The source now pins `@modelcontextprotocol/sdk` 1.32.1, `undici` 6.29.1 and `zod` 4.6.6, with patched overrides for its HTTP-only transitive packages; its audit reports 0. No code, tool names or schemas change.
- **What the bundle carries:** of the patched packages only the SDK (1.30.0 → 1.32.1), `undici` (6.28.1 → 6.29.1), `zod` (4.3.6 → 4.6.6) and `fast-uri` (3.1.8 → 3.1.9) are bundled into the stdio runtime. `proxy-addr`, `body-parser`, `hono`, `qs` and `ip-address` belong to the HTTP transport, which this runtime does not include; they were never in the bundle. `THIRD_PARTY_NOTICES.md` changes only by these four version lines.
- **Packaging:** rebuilt from the pinned commit with `scripts/package_runtime.py` (Node 26.13.1, esbuild from the source build's lockfile). The bundle grows from 2,451,469 to 2,719,565 bytes, the newer SDK and zod.
- **Source checks (packager):** `npm ci`, `npm run build` and `npm test` with 936 tests (923 passed, 0 failed, 13 live tests skipped).
- **Reviewed digest:** renewed in `scripts/validate.py` for the bundle and the notices after comparing the scan hits with the 1.2.9 bundle. The URL matches are identical (118 matches, 96 distinct). The hostname-candidate differences are JavaScript property accesses renamed or added by the dependency upgrade (for example `input2.query`, `zod.def.options`) and zod locale module names (`sk.js`), with no new host.
- **Catalog checks:** `scripts/validate.py`, `claude plugin validate --strict .`, `tests/test_runtime_policy.mjs` and the instruction mirror passed. Python tests: 78 run, 1 failure, 4 skipped. The failure, `test_cold_start_reports_missing_npm`, fails identically on unmodified `main` on the packager's machine: the test copies the `node` binary into a directory without npm, and the local Node build links a shared `libnode` that the copy cannot load.
- **Packaged runtime smoke (launcher CLI, fresh `LAWOSS_STATE_DIR` and `LAWOSS_CACHE_DIR`, 2026-11-29):** `doctor` reported commit 84b4d782, and the MCP server over stdio answered `initialize` and listed 24 tools.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.2.9.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not legal correctness.
