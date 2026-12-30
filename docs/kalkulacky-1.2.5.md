# Kalkulačky 1.2.5 acceptance

Source: `Omni-Legal-Products/mcp-kalkulacky-sk` commit `9b22b9e8b28282ca82b0f5152441b1a8a83c1226` (PR #5). Runtime manifest SHA-256 `6225cda210591a7bbcf2cd1687a7a7db16ad98b077fcf5c195678bcda1259604`.

- **Data:** ECB main refinancing rate 2.90 % from 2026-12-23 added (ECB press release `ecb.mp261217` of 17 December 2026); table coverage to 2026-12-29. The ECB Data Portal API was not reachable from the preparing environment, so the entry was added by hand from the ECB rate table.
- **Effect:** commercial interest for the first half of 2027 uses 10.90 % instead of 10.65 % (§ 1(1) Government Regulation 21/2013); civil delays starting on or after 2026-12-23 use 7.90 % instead of 7.65 % (§ 3 Government Regulation 87/1995). Both provisions were read on Slov-Lex in the version in force on 2027-01-01.
- **Packaging:** `scripts/release_plugin.py`, esbuild 0.28.1. The bundle `runtime/dist/src/server.js` is byte-identical to 1.2.4; only the ECB table changed.
- **Source checks (packager):** build and 322 tests passed. Three new regression tests fail on the previous table.
- **Packaged runtime, 1.2.4 against 1.2.5 (launcher CLI, 2026-12-30, principal 10,000 EUR):** commercial 2027-01-01 to 2027-06-30: 528.12 to 540.52 EUR; commercial fixed from 2026-12-23, 30 days: 95.75 to 97.81 EUR; civil from 2026-12-23, 30 days: 62.88 to 64.93 EUR; civil from 2026-12-22, commercial second half of 2026 and a 2024 civil case: unchanged.
- **Remaining warning:** a calculation that looks up the rate on 2027-01-01 still warns that the table is verified only to 2026-12-29. The warning goes away with a table refreshed on or after 2027-01-01.
- **Codex gate:** not run for this candidate.

Tests establish technical behaviour, not the legal correctness of the result.
