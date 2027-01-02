# Kalkulačky 1.2.6 acceptance

Source: `Omni-Legal-Products/mcp-kalkulacky-sk` commit `ab68598779e6df5749a7b071ef2d85383a201728` (PR #6). Runtime manifest SHA-256 `d419cbc61253dc20a8b4ffe62ff5809fbf7d5cf7faa7d32d1fefe91e4e246002`.

- **Calculation base 2027:** 1,659 EUR, and 1,373 EUR for criminal and misdemeanour matters (§ 1(3) and (4) Decree 655/2004, read on Slov-Lex in the version in force on 2027-01-01). The amounts come from the Slovak Bar Association notice "List advokátom 2027"; the Statistical Office page itself could not be opened.
- **ECB table:** refreshed on 2027-01-02, coverage to 2027-01-02. The rate did not change: 2.90 % since 2026-12-23. Checked against the NBS table (copy of 2027-01-02) and the ECB table (copy of 2026-12-31); the ECB Data Portal API was not reachable from the preparing environment.
- **Packaging:** `scripts/release_plugin.py`, esbuild 0.28.1. The bundle `runtime/dist/src/server.js` is byte-identical to 1.2.5; only the two data tables changed.
- **Source checks (packager):** build and 323 tests passed.
- **Packaged runtime, 1.2.5 against 1.2.6 (launcher CLI, 2027-01-02):** one full act in 2027 used to fail with `MISSING_YEAR`; it now gives 127.62 EUR plus 16.59 EUR flat expenses for a matter of indeterminable value, and 270.54 EUR plus 16.59 EUR for a value of 10,000 EUR. Acts in 2026 and seven interest cases are unchanged. Commercial interest calculated to 2027-01-02 no longer warns about the table coverage.
- **Remaining warning:** a calculation to a date more than 14 days after the table coverage still asks the user to check the current ECB rate. This is intended.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not the legal correctness of the result.
