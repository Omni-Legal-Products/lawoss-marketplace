# Judikáty 1.3.2 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `930cb14593c23a06584e98f243a0498f7b497416` (Omni-Legal-Products/mcp-judikaty-sk#20 on top of the 1.3.1 source; source package version 0.2.5).

Trigger: an alpha tester reported that one case-law search used up a whole ChatGPT 5-hour limit.

- **Whole-decision output is bounded.** `get_decision_full_text`, `export_decision_markdown`, their `_by_reference` variants, `view="full"` and `include=["fullText"]` returned up to 500 000 characters inline by default. Inline output now stops at 40 000 characters with `continueFromOffset`; an explicit `maxCharsTotal` up to 500 000 still works. A saved export keeps the 500 000 default and is not repeated inline when longer than 40 000.
- **Compact JSON.** Tool results are serialized without indentation (about 20 % fewer characters in metadata lists).
- **Ministry search uses AND.** The Ministry API joins plain words with OR over lemmas: `výpoveď nájmu bytu` returned 50 143 hits led by decades-old metadata-only district rulings. A multi-word query without search syntax is now sent with AND (one-letter words dropped), about 5 000 hits on that example; if AND finds nothing the original query runs and a note says so. Quotes, AND/OR/NOT and wildcards pass unchanged. Verified live against the Ministry API on 2026-12-10, including `sortProperty`, quoted phrases and AND.
- **Shorter coverage notes.** Static per-call notes were removed or shortened. The nsud note points to `provider="justice"` with `courtType="Najvyšší súd SR"` for NS case law on a topic (the NS SR portal text index returned 6 decisions for `nájomca`).
- **Skill.** New section "Šetri tokeny" (narrow searches, windowed reading, no whole texts for reading, stop when searches repeat). The remote edition omits the export tool, which it denies.
- **Tools.** 24 tools with unchanged names. `maxCharsTotal` of the export tools lost its default (resolved at run time); descriptions mention the inline limit.
- **Packaging.** Built from the pinned commit with `scripts/release_plugin.py` (Node 22.23.5, esbuild from the source build's lockfile). The bundle differs from 1.3.1 only by the source changes above; URL hosts are identical, `THIRD_PARTY_NOTICES.md` is unchanged. Reviewed digest renewed in `scripts/validate.py`.
- **Source checks (packager):** `npm ci`, `npm run build`, `npm test`: 987 tests, 970 passed, 0 failed, 17 live tests skipped. Source CI `verify` green.
- **Catalog checks:** `scripts/validate.py`, `claude plugin validate --strict .`, the instruction mirror and the Python tests (80 run, 0 failures, 1 skipped) passed.
- **Packaged runtime smoke (Linux x64, Node 22.23.5, launcher `run.mjs mcp`, fresh `LAWOSS_STATE_DIR` and `LAWOSS_CACHE_DIR`, 2026-12-10):** 24 tools listed; export schema and descriptions carry the new limit. Live court sources are not reachable from that environment; the AND query was verified directly against the Ministry API.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.3.1.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not legal correctness or completeness of coverage.
