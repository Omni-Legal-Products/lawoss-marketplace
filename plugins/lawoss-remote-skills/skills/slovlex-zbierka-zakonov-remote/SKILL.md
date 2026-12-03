---
name: slovlex-zbierka-zakonov-remote
description: Vzdialená verzia pre self-hosted server LAWOSS. Použi keď treba presné znenie slovenského zákona alebo iného predpisu — konkrétny paragraf, znenie k dátumu, dôvodová správa k novele, časové znenie po novele s delenou účinnosťou. SK - paragraf, znenie zákona k dátumu, dôvodová správa, Zbierka zákonov, časové znenie, novela zákona, citácia ustanovenia. EN - statute text, provision as in force on a date, explanatory memorandum, Slovak collection of laws, legislative amendment.
---

# Slov-Lex — Zbierka zákonov

> **Vzdialený režim:** server neponúka nástroje `read_saved_markdown`, `save_explanatory_report_markdown` a `save_law_markdown`. Pred postupmi nižšie si prečítaj časť „Vzdialený režim“ na konci.

## Načo to je

Slov-Lex je Zbierka zákonov SR — zdroj samotného znenia predpisov, nie ich výkladu.
Server nájde predpis, vráti konkrétny paragraf v znení k dátumu aj dôvodovú správu.
Je iba na čítanie a nie je právne stanovisko; časové znenie si vždy over voči originálu.

## Kedy sem siahnuť

- **Presné znenie paragrafu k dátumu** — najmä keď sa spor týka staršej skutkovej
  situácie a predpis medzitým prešiel novelou.
- **Argumentácia úmyslom zákonodarcu** — dôvodová správa k predpisu alebo novele.
- **Overenie citácie** — či ustanovenie v podaní zodpovedá vtedajšiemu zneniu.
- **Porovnanie znenia** pred a po konkrétnej novele.
- **Vyhľadanie predpisu**, keď poznáš len tému alebo približný rok, nie číslo.

## Kedy sem nesiahať

| Otázka | Kam namiesto toho |
|---|---|
| Ako súdy dané ustanovenie vykladajú | Judikáty |
| Vyčíslenie nároku podľa predpisu (úrok, poplatok, trovy) | Kalkulačky |
| Je firma zapísaná, kto je štatutár | ORSR |

## Osvedčené postupnosti

1. **Na konkrétny paragraf:** `search` → `get_law` → `get_paragraph`. Článok Ústavy
   alebo novely: `get_paragraph` s `paragraph: "Čl. 5"`.
2. **Na znenie k dátumu:** rovnaký postup, potom `get_version` s dátumom — bez neho
   príde aktuálne znenie.
3. **Na úmysel zákonodarcu:** `get_explanatory_reports` → `get_explanatory_report_text`.
   Ak LP poznáš, zadaj `lp`; `law` + `resolve_lp` použi len pri nových zákonoch.
4. **Na celé znenie vrátane príloh (sadzobníky, zoznamy):** `get_version` a stránkuj cez
   `MCP_NEXT_OFFSET`, kým nepríde `MCP_WINDOW_COMPLETE: true`.
5. **Na uloženie do spisu:** server nič neukladá; text z `get_version` alebo
   `get_explanatory_report_text` odovzdaj v odpovedi, súbor uloží len lokálny plugin `slovlex`.

## Pasce

- **Bez dátumu dostaneš aktuálne znenie.** Pri spore o staršiu skutkovú situáciu to
  nesedí — treba explicitne zadať dátum.
- **Predpis vyhlásený, ale ešte neúčinný** (napr. zákon č. 260/2026 Z. z. Občiansky
  zákonník, účinný od 1. 7. 2027): `get_paragraph` a `get_version` bez dátumu vrátia
  „Nenašlo sa znenie … k dátumu <dnes>“. To neznamená, že predpis neexistuje. Zisti
  účinnosť cez `get_law` (riadok „Účinnosť tohto znenia“ alebo dátum na konci IRI)
  a zavolaj tool znova s `date` = dátum účinnosti. Rovnako pri novele s budúcou
  účinnosťou: dnešné znenie je platné právo, budúce znenie si vyžiadaj dátumom. V odpovedi
  vždy uveď, že ide o znenie s budúcou účinnosťou, ktoré ešte môže zmeniť neskoršia novela.
- **Skratky a hovorové názvy** („NOZ“, „nový OZ“) `search` nemusí nájsť; hľadaj úradný
  názov („Občiansky zákonník“) alebo číslo predpisu.
- **Novely s delenou účinnosťou** menia rôzne časti predpisu k rôznym dňom; over
  výsledok voči originálu, nespoliehaj sa na jeden dátum pre celý predpis.
- **„Účinnosť tohto znenia … do“ nie je koniec predpisu.** Je to koniec konsolidovaného
  znenia. Ak hlavička uvádza „Nasledujúce znenie“, zavolaj tool s jeho dátumom; riadok
  „POZOR: … označené na zmenu alebo zrušenie“ znamená, že ustanovenie mení už vyhlásená novela.
- **Nečíslovaný odsek sa necituje ako „ods. 1“.** Keď `get_paragraph` uvedie
  „odsek nie je číslovaný“, cituj tak, ako odporučí („§ N písm. x)“, alebo len „§ N“,
  keď odsek nemá písmená).
- **Prílohy a poznámky sú na konci znenia.** `get_version` vracia
  telo predpisu, potom „PRÍLOHY“ a „Poznámky pod čiarou“. Pri predpisoch s veľkými
  prílohami (145/1995 ≈ 443 000 znakov) prvé okno prílohy neobsahuje — dočítaj okná, kým
  nie je `MCP_WINDOW_COMPLETE: true`. Príloha, ktorú Slov-Lex má len v PDF, je v texte iba ako odkaz
  „len ako PDF“ — jej obsah treba otvoriť z uvedenej URL.
- **Paragraf citovaný v novele nie je paragrafom novely.** Ak `get_paragraph` povie, že
  „§ N je iba citovaný text novelizačného bodu“, zavolaj ho pre novelizovaný zákon, ktorý
  hláška uvedie, s dátumom od účinnosti novely.
- **Súvisiace odkazy nie sú úplný zoznam.** `get_paragraph` pripája paragrafy toho istého
  zákona len vtedy, keď odkaz jednoznačne patrí jemu; „§ N“ vo vete, ktorá cituje iný zákon
  (napr. „§ 4 …, § 13 … a úľavy podľa § 16 zákona č. 366/1999“), vynechá. Ak potrebuješ
  istotu, prečítaj text ustanovenia sám.
- **„Slov-Lex nemá znenie tohto predpisu“** pri odkaze na iný zákon znamená, že k dátumu
  nie je jeho znenie (typicky zrušený predpis), nie výpadok — zadaj starší `date`.
- **Kontrola desiatok citácií naraz:** načítaj celé znenie cez `get_version` po oknách
  a citácie over v ňom, nie paragraf po paragrafe.
- **Slov-Lex je verejný portál bez zmluvného API.** Zmena štruktúry stránky môže
  dočasne rozbiť parsovanie — skús neskôr.
- **Dôvodová správa nie je k dispozícii ku každému predpisu**, najmä pri starších —
  chýbajúci výsledok neznamená, že správa neexistuje.
- **`resolve_lp` pozná len aktuálne legislatívne materiály.** Pri staršom zákone vráti
  zoznam noviel označených `NOVELA` a nič nevyberie — dôvodová správa novely nevysvetľuje
  pôvodný zákon. Volanie trvá 10–20 s (zoznam eLegislatívy je veľký).

## Vzdialený režim

Táto verzia skillu je pre pripojenie na self-hosted server LAWOSS. Nástroje bežia na serveri, nie na tvojom počítači: nič lokálne neinštaluj a nepoužívaj lokálne CLI. Pripojenie nastavuje používateľ alebo správca, prihlásenie zabezpečuje server, takže pokyny o lokálnom `stdio`, inštalácii alebo o samostatnom nasadení jednotlivej služby (OAuth, bearer, `MCP_AUTH_MODE`, `EXPORT_DIR`) sa na toto pripojenie nevzťahujú. Ak sa postup vyššie líši od tejto časti, platí táto časť.

Tieto nástroje server neponúka; namiesto nich postupuj takto:

- `read_saved_markdown` — server nič neukladá, takže nie je čo spätne čítať; text si vyžiadaj znova cez `get_version` alebo `get_explanatory_report_text`.
- `save_explanatory_report_markdown` — dôvodovú správu čítaj cez `get_explanatory_report_text`.
- `save_law_markdown` — celé znenie vrátane príloh čítaj cez `get_version` po oknách, kým nepríde `MCP_WINDOW_COMPLETE: true`.

Nástroj, ktorý server vyhradil lokálnemu pluginu alebo ho ešte nepreveril, v zozname nástrojov nevidíš a jeho volanie vráti chybu „Tento nástroj je dostupný len v lokálnom plugine.“ Nie je to prázdny výsledok ani výpadok zdroja. Volanie neopakuj a použi náhradu uvedenú vyššie. Ak používateľ potrebuje súbor na disku alebo uložený stav, odporuč mu lokálny plugin `slovlex` z katalógu LAWOSS.
