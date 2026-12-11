# Judikáty 1.3.3 acceptance

Source: `Omni-Legal-Products/mcp-judikaty-sk` commit `3ae8104fbb2cfd5c3da27ad589b6d117def66c6c` (Omni-Legal-Products/mcp-judikaty-sk#21 on top of the 1.3.2 source; source package version 0.2.5).

Trigger: fixes made on 2026-12-11 in the private hosted edition, ported where they apply to a local stdio server without the hosted index. Index, JEV and nightly-job fixes of that edition are not part of this runtime.

- **Ministry paging starts at 1.** The list API answers `page=0` and `page=1` with the first page. `search_decisions` and `find_decisions_by_law` (justice) with `offset = limit` returned the first page again and every later page one page early. An offset that is not a multiple of `limit` now returns exactly that window instead of flooring to a page (offset 5, limit 10 reads page 1 at size 15).
- **Relevance order for free text.** A `search_decisions` query at the general courts asks the Ministry API for `sortProperty=score&sortDirection=DESC` instead of the default oldest-first order; the readability rerank keeps that order among equally readable hits. Filter-only searches stay newest first.
- **One download per decision.** `get_decision_markdown`, `export_decision_markdown` and their `_by_reference` variants read windows through the local text cache, as `get_decision_text` already did.
- **Reading guidance.** `search_decision_text` (`readFullText`) and the skill say to read a decision in windows until `windowComplete` is `true` and to cite only after that (in NS 6Cdo/42/2020 the court's own assessment starts near character 16 400). The remote edition of the skill follows the same text.
- **Tools.** 24 tools with unchanged names and schemas.
- **Packaging.** Built from the pinned commit with `scripts/release_plugin.py` (Node 22.23.5). URL hosts in the bundle are identical to 1.3.2, `THIRD_PARTY_NOTICES.md` is unchanged. Reviewed digest renewed in `scripts/validate.py`.
- **Source checks (packager):** `npm ci`, `npm run build`, `npm test`: 1005 tests, 988 passed, 0 failed, 17 live tests skipped. Source CI `verify` green on the PR head.
- **Live behaviour:** the paging and `score` behaviour of the Ministry API was measured live in the private edition on 2026-12-11; it was not re-measured from the packaging environment, which cannot reach the court portals.
- **Still refused by current app builds:** `runtime/dist/src/server/index.js` remains over the installer's 1 MiB file limit, as in 1.3.2.

Tests establish technical behaviour, not legal correctness or completeness of coverage.
