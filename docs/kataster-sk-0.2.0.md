# Kataster SK 0.2.0

Lokálny plugin spúšťa cez uvx [verejné vydanie 0.5.0](https://github.com/braklo/kataster-mcp/tree/cb728537847911b582bb163662ea008f58a688a6). Adresu balíka a SHA-256 obsahuje [záznam vydania](../releases.json). Všetkých 51 súborov balíka vo wheeli sa zhodovalo so zdrojmi v označenom commite.

V pôvodnom projekte prešlo 359 offline testov. V izolovanom profile Codexu sa podarila aktualizácia lokálneho katalógu z 0.1.0 na 0.2.0 aj návrat na 0.1.0. Test cez nainštalovaný manifest s prázdnou cache overil SHA-256, spustenie cez stdio, 16 nástrojov, štyri postupy MCP, prevod súradníc a stav servera. Test nevyžaduje prístup na portál katastra.

Na zopakovanie použite `uv run --no-project --python 3.13 scripts/smoke_kataster.py`. Inštalácia a obmedzenia sú v [návode pluginu](../plugins/kataster-sk/README.md).
