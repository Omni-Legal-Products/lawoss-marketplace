# Judikáty 1.3.0 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `61919e2f34881e07231005963f25510f24059925` (Omni-Legal-Products/mcp-judikaty-sk#17 on top of the 1.2.11 source; source package version 0.2.5). Port of the reviewed provider from the maintainer's upstream draft (originalmagneto/judikaty-mcp#83).

- **New source: Najvyšší správny súd SR (`nssud`).** Decisions come live from the official portal API `www.nssud.sk/wp-json/nssud/v1/rozhodnutia/search` with ECLI, IČS, first-instance court and case number, outcome, keywords, legal sentence and applied provisions. Text is extracted from the official PDF on demand (Poppler). No local index, no new process, no stored PDF links (they expire after 12 hours).
- **Auto mode.** `provider="auto"` asks `nssud` only when `courtName` names the NSS SR (full name or `Najvyšší správny súd SR`, `NSS SR`, `NSS`), and for an `ECLI:SK:NSSSR:` reference. The other legs receive the full court name; the metadata-only justice record of the same decision is merged into the NSS item. Every other query behaves as in 1.2.11.
- **Health.** The `nssud` probe and the existing `nsud` probe each stop after 10 seconds. Before, a slow NS SR portal (HTTP 504 after about a minute, retried) held `get_provider_health` for about 3 minutes, past the client's 60-second limit; 1.2.11 has the same defect.
- **Dependencies.** `cross-spawn` 7.0.6 → 7.1.2 in the source lockfile (GHSA-ghv9-86vm-4v8m, flagged by `npm audit` in source CI). It is not part of the bundle.
- **Tools.** 24 tools with unchanged names. The only schema change is the additional `nssud` value of `provider` in 14 tools.
- **Catalog.** `www.nssud.sk` added to the judikaty `publicHosts`. The separate alpha plugin `nssud-sk` (#70) is withdrawn in the same release, with its launcher validation, test and CI step.
- **Packaging.** Built from the pinned commit with `scripts/release_plugin.py` / `package_runtime.build` (Node 22.23.5, esbuild from the source build's lockfile). Two builds of the same source produced identical bundles.
- **Source checks (packager):** `npm ci`, `npm run build` and `npm test` with 970 tests (954 passed, 0 failed, 16 live tests skipped). Source CI `verify` green.
- **Reviewed digest:** renewed in `scripts/validate.py` for the bundle after comparing scan hits with the 1.2.11 bundle. URL matches grew from 118 (96 distinct) to 120 (98 distinct); the only additions are `https://www.nssud.sk` and `https://www.nssud.sk/wp-json/nssud/v1`. `THIRD_PARTY_NOTICES.md` is unchanged.
- **Catalog checks:** `scripts/validate.py`, `claude plugin validate --strict .`, `tests/test_runtime_policy.mjs`, the instruction mirror and the Python tests (80 run, 0 failures, 1 skipped) passed.
- **Packaged runtime smoke (macOS arm64, Node 26.14.0, launcher CLI, fresh `LAWOSS_STATE_DIR` and `LAWOSS_CACHE_DIR`, 2026-12-03, read-only public sources):** `doctor` reported the source commit; 24 tools listed. NSS full-text search, search by a first-instance case number (`64Cb/133/2025` → `18SKomp/3/2026`), identity by ECLI in auto mode and PDF text extraction passed. Auto mode with `courtName` `Najvyšší správny súd SR` and `NSS SR` returned one merged item without a court-name error. Justice, NS SR, ÚS SR and auto searches without an NSS court name returned the same items as 1.2.11. Peak RSS per call 92–113 MB, unchanged from 1.2.11. Source upstream live tests (`LIVE_INTEGRATION=1`, `tests/integration/nssud-live.test.ts`) passed 3/3.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.2.11.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not legal correctness or completeness of NSS SR coverage.
