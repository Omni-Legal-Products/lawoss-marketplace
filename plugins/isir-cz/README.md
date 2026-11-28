# Insolvenční rejstřík ČR (ISIR) · LAWOSS

Skill-only plugin for reading the Czech Insolvency Register (Insolvenční rejstřík — ISIR). The skill queries the official public web services of the Ministry of Justice of the Czech Republic (`isir.justice.cz`) over HTTPS/SOAP and reads public proceeding details and documents, enforcing direct links for human verification. No MCP server, runtime, API key, or registration is required.

This package ships no MCP configuration, server, runtime, or credentials. Public endpoint availability was verified on 2026-11-28.

Authored as in-repository guidance in `plugins/isir-cz`, recorded in `releases.json` under `inRepoSkills`. Maintainer review of the skill text is required before merging. No separate runtime is approved or distributed.

After the review branch is merged, install the skill with `codex plugin add isir-cz@lawoss` or `/plugin install isir-cz --marketplace Omni-Legal-Products/lawoss-marketplace`.
