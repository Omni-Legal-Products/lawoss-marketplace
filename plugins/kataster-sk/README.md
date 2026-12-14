# Kataster nehnuteľností SR

Plugin spúšťa na tomto počítači Python server `kataster-mcp` 0.5.0. Podľa adresy vyhľadá parcelu, porovná dva importované výpisy LV a pripraví správu o pozemku. Mapu uloží ako PNG, HTML, GeoJSON, KML, DXF alebo projekt QGIS v ZIP. Na podklad PNG a HTML možno zvoliť historické ortofoto. Hranice parciel ostávajú súčasné.

Doplnok 0.3.0 pridáva postup pre [CICA](skills/kataster-sk/SKILL.md). Asistent s prehliadačom vie podľa adresy a mena dohľadať byt v konkrétnom dome a porovnať ťarchy v detaile so súhrnom. Na tento krok potrebuje prístup k portálu. Lokálny server zostáva vo verzii 0.5.0 a nemá vlastný konektor CICA.

## Inštalácia

1. Nainštalujte **uv** od Astral. Na macOS s Homebrew použite `brew install uv`, na Windows `winget install --id astral-sh.uv -e`. Na Linuxe je k dispozícii [inštalátor projektu Astral](../../docs/kataster-sk-0.1.0.md#sources). V novom termináli overte `uvx --version` a reštartujte klienta. LAWOSS na Macu hľadá uvx aj v adresári Homebrew a v `~/.local/bin`.
2. V marketplace LAWOSS zvoľte **Kataster nehnuteľností SR** a povoľte lokálny konektor. V Codexe použite `codex plugin add kataster-sk@lawoss`, v Claude Code `/plugin install kataster-sk@lawoss`. V oboch prípadoch najprv pridajte marketplace podľa [návodu](../../README.md#inštalácia).
3. V novej relácii požiadajte o `kataster_status`. Pri prvom štarte potrebuje uvx internet na získanie Pythonu 3.13 (ak chýba), konkrétneho wheelu z PyPI a závislostí. Ďalšie spustenia používajú lokálnu cache. Doplnok nevyžaduje účet, API kľúč ani privátny repozitár. Ak klient hlási chýbajúci príkaz, overte inštaláciu uvx na tom počítači, na ktorom sa spúšťa konektor.

Pre samostatný CLI test tej istej verzie stačí `uvx --python 3.13 --from kataster-mcp==0.5.0 sk-kataster doctor`. Nástroje, získanie výpisu a rozsah údajov opisuje [skill](skills/kataster-sk/SKILL.md).

## Dáta a zdroj

Pri sieťovom vyhľadávaní server oslovuje zdroje katastra. Importované výpisy spracúva lokálne. Údaje v odpovedi môže dostať poskytovateľ modelu podľa nastavení vášho AI klienta. Cesty k databázam a stav spoločných limitov zobrazí `kataster_status`.

Autorom MIT servera je Branislav Klocok. Použitý zdroj `braklo/kataster-mcp` má tag `v0.5.0` a commit `cb728537847911b582bb163662ea008f58a688a6`. Presná adresa wheelu z PyPI a jeho odtlačok SHA-256 sú v [zázname vydania](../../releases.json). Pri kontrole vydania CI stiahne wheel a overí jeho SHA-256. Pri lokálnom štarte uvx používa jeho pevnú HTTPS adresu na PyPI a závislosti vyberá podľa požiadaviek vydania. Licencia pôvodného servera je vo wheeli. [Licencia pluginu LAWOSS](LICENSE).
