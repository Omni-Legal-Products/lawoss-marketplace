# OZ 2027 · Porovnanie úprav a použiteľné právo

Slovenský skill pre dve otázky pri prechode na Občiansky zákonník č. 260/2026 Z. z.

- **A · Porovnanie právnej úpravy** overí časové znenia, vecné rozdiely, praktické dôsledky a istotu korešpondencie aj bez zadaného prípadu.
- **B · Použiteľné právo na konkrétny prípad** vyhodnotí prechodné pravidlá po otázkach a až potom porovná overené ustanovenia. Uvedie podmienky, chýbajúce údaje a rozdiel medzi použitím na prípad a porovnaním.

Režim možno zadať výslovne alebo ponechať výber podľa otázky. Prvá verzia pokrýva slovenské zmluvné otázky vrátane nájmu, súvisiace vecné práva, zabezpečenie a režim lehôt. Samostatná mimozmluvná škoda, výpočet lehôt a automatický prepis vzorov patria do samostatných postupov.

## Pred spustením v LAWOSS

Nainštalujte **Slov-Lex** (`slovlex`) z LAWOSS Marketplace a zapnite ho v **Nastavenia → Integrácie**. Skill pred overením zdrojov použije `lawoss_integrations`, ktorý vráti názvy a stavy pripojení v aktuálnom chate. Pôvod záznamu nástroj samostatne nedokladá. Pri jedinom zhodnom pripojení uvedie vo výstupe jeho skutočný názov a hranicu overenia pôvodu. Pri viacerých kandidátoch alebo rozpore s pôvodom z Marketplace požiada o identifikáciu správneho pripojenia.

Balík nemá strojovo deklarovanú závislosť (import vracia prázdne `requirements`). Natívna inštalácia z LAWOSS Marketplace v produktovom commite `738f30b69da2d906280d1b8cfe8297b247d54a7f`, skontrolovanom 9. 12. 2026, vyhodnotenie závislostí zo všeobecného importéra nepoužívala. Kontrola preto prebieha aj v skille pri každom použití. Balík neobsahuje vlastný MCP server. Ak sa namiesto nedostupnej integrácie použije oficiálny web, výstup označí náhradný zdroj a dôvod. Ak chýba aj oficiálne znenie, výstup označí zistenie za neoverené. Marketplace Judikáty sa používajú, ak otázka vyžaduje súdny výklad.

## Náhľad v LAWOSS

Verzia 0.2.0 používa natívny komponent **LegalComparisonReport** z katalógu OpenUI. Komponent drží schválený [návrh LAWOSS](https://github.com/Omni-Legal-Products/lawoss-marketplace/tree/b8966ce34a22b433490641d3a4a16d436549b91d) v `docs/review/oz-2027`: skutočné logo, ornament, typografiu, záver, dve znenia ku každej otázke a pramene. Model dodáva štruktúrované právne údaje, nie vlastný vzhľad. Na úzkom paneli sa obe strany otázky zoradia pod seba. Rozbaliteľné citáty dopĺňajú viditeľné podmienky a citácie.

Režim A zobrazuje rozdiely bez štítkov použiteľnosti na prípad. Režim B zobrazuje záver a podmienky pri každej otázke, neistoty a podľa potreby časovú os. Pri chýbajúcom prameni nevznikne pozitívny štítok použiteľnosti. Dátum overenia ostáva zachovaný po uložení a otvorení.

Náhľad vzniká neuložený a ukladá ho používateľ. Úplná textová náhrada obsahuje rovnaké podmienky a citácie. Ak staršia alfa komponent nemá, skill poskytne text a vysvetlí potrebu aktualizácie LAWOSS. Návrh nenahrádza prefarbenými základnými kartami.

Produktová implementácia a akceptácia nadväzujú na koordinačný PR #145. Balík je skill-only, napísaný priamo v tomto repozitári; jeho distribučná evidencia patrí do `releases.json` pod `inRepoSkills`. Neobsahuje vlastný server ani nové pripojenie.

## Overenia balíka `db2427e`

| Overenie | Rozsah a verzie |
|---|---|
| Automatický výber a živý Slov-Lex v LAWOSS · 9. 12. 2026 | Balík `db2427ee3ef9e851d58e0aebd17c09fc2d518868`, lokálny macOS build LAWOSS `0.0.0` bez zaznamenanej revízie produktu, engine `2.1.4-legalwork.lawoss-project-stop.1`, OpenAI GPT-6.1 Sol. V jednom syntetickom prípade model automaticky vybral skill, použil reálne znenia zo Slov-Lexu a vytvoril neuložený náhľad. Test použil launcher Slov-Lex 1.1.6 zo zdrojového commitu `4b71941a6be74a81dabc57f169b8df5d63903601` v konfigurácii izolovaného pracovného priestoru. |
| Samostatná kontrola skutočného importu · 9. 12. 2026 | Produktový commit `951f52dea694e28f8e03376214d7580a32c2c8ed`, balík `db2427e` a marketplace Slov-Lex 1.1.6 (`4b71941a6be74a81dabc57f169b8df5d63903601`). Import v izolovanom profile vytvoril jeden Slov-Lex konektor, ktorý sa dal zapnúť. Overené boli živé volania konektora a úplné HTML paragrafy § 517, § 1893, § 545 a § 546. Tento test nepokrýva celý rozhovor s modelom ani spracovanie PDF. |

Podrobnosti sú v PR #50 a jeho revízii z 9. 12. 2026.

## Natívny test vybraných scenárov · 9. 12. 2026

Na commite `b314a12277bba321b2e6f20c4ce3ca01cab8d263` v LAWOSS `0.0.0` pre macOS arm64, s engine `2.1.4-legalwork.lawoss-project-stop.1` a modelom GPT-6.1 Sol, model pri skúške syntetických scenárov automaticky načítal nový skill a použil živý Slov-Lex. Konektor využíval marketplace launcher v existujúcej testovacej konfigurácii. Pôvod inštalácie z natívneho katalógu táto skúška nedokladá.

Náhľad bežného prípadu vznikol neuložený a tester ho ovládaním „Uložiť“ uložil do skúšobného priečinka, zavrel jeho kartu a znova otvoril uložený report s pôvodným dátumom. Pri neznámom dátume sa najskôr zobrazili podmienené vetvy v chate. Na výslovnú požiadavku vznikol aj natívny OpenUI report s označenou neistotou. V oboch náhľadoch OpenUI model nesprávne označil aj doterajšiu účinnú verziu za budúcu. Bežný náhľad navyše zoskupil znenia do jedného zoznamu. Po skúške pribudol pokyn, podľa ktorého má model skontrolovať časový štítok každého zdroja a vykresliť dve karty pre každú otázku.

Opakovaná natívna skúška na commite `d924aba0cd8a0381d72acc6e37bb6958f24c029d` overila v jedinom syntetickom prípade s vyžiadaným OpenUI dve párové karty, rozlíšenie účinného doterajšieho znenia od budúceho nového znenia a zhodné označenie verzií v textovej náhrade. Skúška použila ten istý build, model a testovacie pripojenie.

## Verzia 0.2.3

Izolovaný test 11. 12. 2026: Luna 5.6 v režime B (krátka otázka na použiteľné právo pri konkrétnej zmluve) dala správny záver, ale report nevytvorila ani s 0.2.2. Skill preto na začiatku časti Výstup a v opise výslovne určuje, že každá odpoveď v LAWOSS končí reportom cez `view_catalog` a `view_create`, aj pri krátkej otázke v režime B. Komponent a schéma sa nemenia.

## Verzia 0.2.2

Izolovaný test 11. 12. 2026 s modelom Luna 5.6: na zadanie s konkrétnou zmluvou model vložil do jedného reportu dva objekty (režim A aj B) a komponent, ktorý zobrazuje práve jeden report, ukázal iba všeobecnú chybu. Skill preto vyžaduje práve jeden report v `rows` a pri potrebe oboch režimov dve volania `view_create`. Dátum overenia (`verifiedAt`) sa píše v slovenskom tvare, lebo komponent ho zobrazuje doslovne. Komponent a schéma sa nemenia.

## Verzia 0.2.1

Izolovaný test alfy LAWOSS 0.2.1-alpha.39.g2ca0534 (11. 12. 2026) ukázal, že model poslal `limitations` ako pole a komponent zobrazil iba všeobecnú chybu; v režime A report vôbec nevytvoril. Skill preto výslovne určuje `limitations` ako jeden reťazec a vyžaduje report v oboch režimoch. Komponent a schéma sa nemenia.

## Akceptácia verzie 0.2.0

Nová skúška 9. 12. 2026 overila automatický aj výslovný výber A/B, živý Slov-Lex importovaný z LAWOSS Marketplace, vypnutý a chýbajúci konektor, podmienené závery, natívne zobrazenie a uloženie s opätovným otvorením. Podrobnosti, hranice overenia a snímky sú v [zázname akceptácie](../../docs/review/oz-2027/acceptance-0.2.0.md).

## Pred vydaním

Lokálna implementácia ešte nie je vydaná alfa. Treba publikovať skontrolovanú revíziu Marketplace, pripnúť ju do produktového katalógu, dokončiť produktové CI a získať schválenie správcu. Historické skúšky vyššie dokumentujú vývoj; aktuálny rozsah overenia určuje záznam akceptácie 0.2.0.
