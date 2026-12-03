# Slov-Lex 1.1.6 acceptance

Source: `Omni-Legal-Products/mcp-slovlex` commit `4b71941a6be74a81dabc57f169b8df5d63903601` (mcp-slovlex#7, the same change as the personal upstream slov-lex-mcp-deploy#15). Runtime manifest SHA-256 `a956c6e178589973a9c8d68eec38a98205979ce4c85f14ca1db4605fcf095bab`.

- **Fix:** laws promulgated but not yet in effect (e.g. zákon č. 260/2026 Z. z. Občiansky zákonník, effective 1. 7. 2027). `get_version`, `get_paragraph` and `save_law_markdown` without a date now return the first effective date and a `date=…` hint instead of a bare "Nenašlo sa znenie"; for a repealed law they name the last version date. `search` recognises code abbreviations (NOZ, OZ, ObZ, ZP, CSP, CMP, SSP, TZ, TP, ZVO), retries without "nový", and marks results with future effect. Tool names and input schemas are unchanged.
- **Dependencies:** `npm audit fix` in the source (cross-spawn 7.1.2, GHSA-ghv9-86vm-4v8m). The bundled third-party notices change only in versions: fast-uri 3.1.9, undici 7.30.2, zod 4.6.7.
- **Packaging:** `scripts/release_plugin.py --plugin slovlex --version 1.1.6` from the pinned commit (Node 22.23.5, esbuild 0.27.2 from the source lockfile). Source tests passed in the packager. `dist/pdf.worker.mjs` is byte-identical to 1.1.5.
- **Reviewed digests renewed** in `scripts/validate.py` for `runtime/THIRD_PARTY_NOTICES.md` and `runtime/dist/index.js`. The new bundle adds no URL host; the only new hostname-shaped string is a zod property access whose name ends in `local`.
- **Catalog checks:** Python tests, `scripts/validate.py`, `claude plugin validate --strict .` and instruction mirrors.
- **Codex gate:** not run for this candidate.
- **Unchanged limitation:** the app installer's 1 MiB per-file limit still refuses `runtime/dist/index.js` and `runtime/dist/pdf.worker.mjs` (see 1.1.5).

Tests establish technical behaviour, not the legal correctness or currency of statutory text.
