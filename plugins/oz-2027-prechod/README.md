# OZ 2027 · Porovnanie úprav a použiteľné právo

Slovenský skill pre dve otázky pri prechode na Občiansky zákonník č. 260/2026 Z. z.

- **A · Porovnanie právnej úpravy** overí časové znenia, vecné rozdiely, praktické dôsledky a istotu korešpondencie aj bez zadaného prípadu.
- **B · Použiteľné právo na konkrétny prípad** vyhodnotí prechodné pravidlá po otázkach a až potom porovná overené ustanovenia. Uvedie podmienky, chýbajúce údaje a rozdiel medzi použitím na prípad a porovnaním.

Režim možno zadať výslovne alebo ponechať výber podľa otázky. Prvá verzia pokrýva slovenské zmluvné otázky vrátane nájmu, súvisiace vecné práva, zabezpečenie a režim lehôt. Samostatná mimozmluvná škoda, výpočet lehôt a automatický prepis vzorov patria do samostatných postupov.

## Pred spustením v LAWOSS

Nainštalujte **Slov-Lex** (`slovlex`) z LAWOSS Marketplace a zapnite ho v **Nastavenia → Integrácie**. Skill pred overením zdrojov použije `lawoss_integrations`, ktorý vráti názvy a stavy pripojení v aktuálnom chate. Pôvod záznamu nástroj samostatne nedokladá. Pri jedinom zhodnom pripojení uvedie vo výstupe jeho skutočný názov a hranicu overenia pôvodu. Pri viacerých kandidátoch alebo rozpore s pôvodom z Marketplace požiada o identifikáciu správneho pripojenia.

Balík nemá strojovo deklarovanú závislosť (import vracia prázdne `requirements`). Natívna inštalácia z LAWOSS Marketplace v produktovom commite `738f30b69da2d906280d1b8cfe8297b247d54a7f`, skontrolovanom 9. 12. 2026, vyhodnotenie závislostí zo všeobecného importéra nepoužívala. Kontrola preto prebieha aj v skille pri každom použití. Balík neobsahuje vlastný MCP server. Ak sa namiesto nedostupnej integrácie použije oficiálny web, výstup označí náhradný zdroj a dôvod. Ak chýba aj oficiálne znenie, výstup označí zistenie za neoverené. Marketplace Judikáty sa používajú, ak otázka vyžaduje súdny výklad.

## Náhľad v LAWOSS

Aktuálna šablóna používa komponenty OpenUI a páruje znenia po otázkach. Uvádza vecný rozdiel, praktický dopad, podmienky a citované pramene s dátumom overenia. Šablóna používa responzívny rozklad OpenUI, ktorý v úzkom paneli ukladá obe strany jednej otázky pod seba. Plnohodnotný textový výstup zachováva rovnaké citácie a podmienky. Náhľad je pri vytvorení neuložený. Uloženie robí používateľ.

Značková hlavička so skutočným logom a ornamentom podľa [vizuálneho návrhu](https://github.com/Omni-Legal-Products/lawoss-marketplace/tree/b8966ce34a22b433490641d3a4a16d436549b91d) v `docs/review/oz-2027` vyžaduje spoločný komponent alebo podporu renderera v produkte. Rozsah a prepojenie s produktovým PR sú predmetom špecifikácie 0021 (koordinačný PR #145).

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

## Pred vydaním

Na finálnom commite treba v LAWOSS zopakovať automatický aj výslovný výber oboch režimov, všetky právne a zdrojové scenáre zo specu, natívne zobrazenie bežného výsledku aj neistoty, textový výstup, uloženie a opätovné otvorenie používateľom. Test izolovaného profilu má doložiť pripojený, vypnutý aj chýbajúci Slov-Lex a automatickú voľbu správneho konektora. Pri opakovanej skúške skontrolovať aj štítok už účinnej verzie vyžiadanej k budúcemu dňu, párovanie do dvoch kariet a snímky finálneho zobrazenia v LAWOSS.

Balík je rozpracovaný v Marketplace PR #50. Zaradenie do slovenskej sekcie a vydanie čakajú na tímové schválenie špecifikácie, dokončenie produktových závislostí, overenie v LAWOSS a schválenie finálneho balíka správcom Marketplace.
