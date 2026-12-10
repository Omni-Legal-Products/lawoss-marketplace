# Judikáty 1.2.9 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `2438c9c0a7df5868f6b081d503a2f4b483f699f1` (branch `fix/text-heads-index`, Omni-Legal-Products/mcp-judikaty-sk#8, on top of 93ee32a; source package version 0.2.5). Runtime manifest SHA-256 `aa8eca2172643547a04ecf569bbbfe03ce1cd01dd3a4e0709004365c74749ab6`.

- **Fix:** `search_decision_text` and `search_decisions` read the opening of a hit's stored text to recover a missing spisová značka. The `provider_texts` lookup filtered on id alone, which the `UNIQUE(provider, id)` index cannot serve, so SQLite scanned every stored text on the request thread. The lookup now constrains provider and id and runs on the index. A hit no longer borrows the text head of another provider's decision with the same id.
- **Packaging:** rebuilt from the pinned commit with `scripts/package_runtime.py` (Node 24.19.0, esbuild 0.28.2 from the source build's lockfile). The bundle diff is only the text-head lookup in `law-index-store` and its call site in `decision-identity`. `THIRD_PARTY_NOTICES.md`, `package.json`, `LICENSE` and the task JSON files are byte-identical to 1.2.8.
- **Source checks (packager):** `npm ci`, `npm run build` and `npm test` with 936 tests (923 passed, 0 failed, 13 live tests skipped).
- **Reviewed digest:** renewed in `scripts/validate.py` after comparing the scan hits with the 1.2.8 bundle. The URL matches are identical (118 matches, 96 distinct). The hostname-candidate matches differ only by JavaScript property accesses in the changed function (for example `subject.provider`, `row.id`), with no new host.
- **Catalog checks:** Python tests, `scripts/validate.py`, `claude plugin validate --strict .` and the instruction mirror passed.
- **Packaged runtime smoke (launcher CLI, fresh `LAWOSS_STATE_DIR` and `LAWOSS_CACHE_DIR`, 2026-11-29):** `doctor` reported commit 2438c9c0 and `tools` listed 24 tools.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.2.8.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not legal correctness.
