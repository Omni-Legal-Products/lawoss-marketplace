# Komentáře Open Commentary · LAWOSS

Skill-only plugin for the Open Commentary corpus (https://open-commentary.com):
open, paragraph-by-paragraph commentaries on Czech, Slovak and EU legislation
(and further national sections), published as Markdown on GitHub under the
Apache-2.0 licence. The skill reads the public JSON catalog and the raw
Markdown files over HTTPS. No key or registration is needed.

The commentaries are a secondary source written by an attorney with AI tools.
They are not official legislation or peer-reviewed literature. The skill uses
them for navigation and interpretation and requires the agent to verify the
wording of every provision in e-Sbírka or Slov-Lex and every decision in a
case-law source before citing it.

The catalog and the files are static pages and raw GitHub content, not a
contractually guaranteed API; they were verified on 2026-12-08. This package
ships no MCP configuration, server, runtime, endpoint configuration or
credentials.

Authored as in-repository guidance in `plugins/open-commentary`, recorded in
`releases.json` under `inRepoSkills`. Maintainer review of the skill text is
required before merging. No separate runtime is approved or distributed.

After the review branch is merged, install the skill with
`codex plugin add open-commentary@lawoss` or
`/plugin install open-commentary --marketplace Omni-Legal-Products/lawoss-marketplace`.
