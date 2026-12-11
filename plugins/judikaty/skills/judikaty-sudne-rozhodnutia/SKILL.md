---
name: judikaty-sudne-rozhodnutia
description: Použi pri otázkach na slovenskú judikatúru — ako súdy vykladajú konkrétne ustanovenie, hľadanie rozsudku podľa spisovej značky alebo ECLI, overenie procesného osudu rozhodnutia, podpora argumentácie judikatúrou. SK - rozsudok, judikatúra, výklad ustanovenia, spisová značka, ECLI, ustálená prax súdov. EN - case law, court ruling, judicial interpretation, docket number, ECLI, precedent.
---

# Judikáty — slovenské súdne rozhodnutia

## Načo to je

Server prehľadáva rozhodnutia Ministerstva spravodlivosti, Najvyššieho súdu, Najvyššieho
správneho súdu a Ústavného súdu naživo v ich databázach. Ak má inštalácia lokálny index (hostované nasadenie), pridáva
fulltext a citačné vzťahy medzi rozhodnutiami; desktopová inštalácia ho bežne nemá.
Je iba na čítanie a nie je právne stanovisko — nájdené rozhodnutie si vždy over, kým
z neho v podaní vychádzaš.

## Kedy sem siahnuť

- **Ako súdy vykladajú konkrétne ustanovenie** — podpora argumentácie výkladom, nie
  len znením.
- **Dohľadanie rozhodnutia**, keď poznáš spisovú značku, ECLI alebo IČS.
- **Overenie procesného osudu veci** — bolo rozhodnutie potvrdené, zmenené, zrušené?
- **Zisťovanie protichodnej praxe** naprieč súdmi pred podaním.
- **Čítanie dlhého rozsudku** bez opakovaného sťahovania toho istého dokumentu.

## Kedy sem nesiahať

| Otázka | Kam namiesto toho |
|---|---|
| Samotné znenie vykladaného ustanovenia | Slov-Lex |
| Vyčíslenie nároku (úrok, trovy, poplatok) | Kalkulačky |
| Je firma zapísaná, kto je štatutár | ORSR |

## Osvedčené postupnosti

1. **Na konkrétne rozhodnutie:** `get_decision_by_reference` podľa ECLI, značky alebo ID.
   Ak výsledok hlási `matched: false` s poznámkou „Ambiguous reference“, rovnaká značka je
   na viacerých súdoch — vyber kandidáta podľa súdu a zopakuj dotaz s jeho `providerId`
   alebo ECLI. Značky ÚS („PL. ÚS 3/09“, „III. ÚS …“) nájde aj predvolený režim `auto`.
2. **Na hľadanie rozhodnutí a výklad ustanovenia:** `search_decisions` (živé databázy súdov)
   a `find_decisions_by_law`. `search_decision_text` je fulltext nad lokálnym indexom; ak
   index chýba, sám prejde na živé vyhľadávanie a vráti `mode: "live_fallback"` a
   `fullTextSearch: false` — vtedy ide o metadáta a kľúčové slová, nie fulltext odôvodnenia.
3. **Na procesný osud:** `get_decision_treatment`, prípadne celá reťaz cez `get_case_chain`.
   Výsledok s príznakom `textEstimate` alebo s textom „odhad z textu výroku“ si over
   v samotnom rozhodnutí (`get_decision_markdown_by_reference`), kým naň v podaní spoliehaš.
4. **Na Najvyšší správny súd SR (správne súdnictvo, kasačné sťažnosti, dane, azyl,
   sociálne veci):** `search_decisions` s `provider: "nssud"` alebo s `courtName:
   "Najvyšší správny súd SR"`. Bez toho režim `auto` NSS SR nepýta. Rozhodnutie podľa
   ECLI `ECLI:SK:NSSSR:…` nájde aj `get_decision_by_reference` v režime `auto`.
5. **Na text rozhodnutia:** `get_decision_markdown` (podľa `provider` a `id` zo zásahu)
   alebo `get_decision_markdown_by_reference` po oknách — opakuj s `offsetChars` =
   `nextOffset`, kým `windowComplete` nie je `true`, a cituj až po dočítaní. V rozhodnutiach
   o dovolaní býva vlastné posúdenie súdu až za rekapituláciou nižších súdov a námietok strán
   (NS 6Cdo/42/2020 asi od znaku 16 400, teda za prvým oknom 12 000 znakov). Ďalšie okná
   idú z lokálnej cache textu, dokument sa nesťahuje znova.

## Šetri tokeny

Každá odpoveď nástroja zostáva v kontexte a model ju posiela znova pri každom ďalšom kroku.
Rešerš s desiatkami volaní a celými textmi preto rýchlo minie limit predplatného.

- **Začni úzko.** `find_decisions_by_law` s číslom predpisu a paragrafom, alebo
  `search_decisions` s 2 až 4 odbornými slovami, `view: "compact"` a `limit` najviac 10.
  Databáza ministerstva hľadá slová spolu (AND), frázu daj do úvodzoviek
  (`"výpoveď z nájmu bytu"`). Voľný text sa pri všeobecných súdoch radí podľa relevancie;
  pridaj súd alebo `dateFrom`, ak chceš len novšiu judikatúru.
- **Judikatúra NS SR k téme:** `search_decisions` s `provider: "justice"` a
  `courtType: "Najvyšší súd SR"`. Vlastný textový index portálu NS SR (`provider: "nsud"`
  s `query`) pokrýva len časť rozhodnutí; slabý výsledok tam neznamená, že judikatúra nie je.
- **Nečítaj celé texty naslepo.** Z výsledkov vyber 2 až 3 najrelevantnejšie rozhodnutia
  (najvyššie súdy, `availability: "text_available"`) a čítaj ich cez
  `get_decision_markdown_by_reference` s `maxChars` 6000 až 12000. Rozhodnutie, z ktorého
  budeš citovať, dočítaj po `windowComplete: true`; pri ostatných stačí prvé okno.
- **`get_decision_full_text`, `export_decision_markdown` a `view: "full"` nepoužívaj na
  čítanie.** Vracajú najviac 40 000 znakov naraz (asi 13 000 tokenov); nálezy ÚS majú aj
  150 000 znakov. Celý text na archiváciu ulož cez `saveToDefaultPath` (súbor vznikne tam,
  kde beží server), nie do konverzácie.
- **Nepýtaj to isté dvakrát.** Rozhodnutie, ktoré už máš v kontexte, znova nesťahuj. Ak dva
  dotazy po sebe nevrátia nič nové, zastav sa, zhrň, čo máš, a navrhni používateľovi ďalší
  krok namiesto ďalších pokusov.
- **Metadata-only výsledky nečítaj.** Pri `availability: "metadata_only"` text nie je,
  ďalšie volania naň len míňajú tokeny.

## Pasce

- **NSS SR beží len naživo z portálu nssud.sk.** Nie je v lokálnom indexe, preto
  `search_decision_text`, `find_decisions_by_law`, `get_decision_treatment` ani
  `get_case_chain` ho zatiaľ nepokrývajú. Fulltextový dotaz musí mať aspoň 4 znaky
  a nesmie obsahovať dvojbodku. Odkaz na PDF platí 12 hodín, preto ho neukladaj; trvalý
  odkaz je `sourceUrl`. Filter spisovej značky nájde rozhodnutie NSS SR aj podľa značky
  súdu prvého stupňa (vidno ju v `relatedCase`).

- **ÚS metadáta nie sú výrok dokumentu.** `merit` pri ÚS je výsledok prerokovania celého
  spisu a vypĺňa sa len pri rozhodnutí, ktoré spis končí (nález, odmietnutie, zastavenie).
  Položky „Namietané ustanovenie“ v `citedRegulations` sú ustanovenia, ktorých porušenie
  namieta sťažovateľ, nie predpisy citované v rozhodnutí; filter `citedLaw` pre ÚS hľadá
  práve ich.
- **Chýbajúci lokálny index nie je „žiadne rozhodnutia“ ani „bez zásahu“.** Na desktope index
  bežne nie je. `get_decision_treatment`, `get_case_chain` a oba štatistické nástroje vtedy
  vrátia `availability.status: "not_available_on_this_installation"`, `manage_watchlist list`
  `treatmentAvailability.status` a pri položke `treatmentStatus` s tou istou hodnotou —
  povedz používateľovi, že sa to tu overiť nedá, nie že sa nič nenašlo. Ak má server index mať, `get_nsud_index_stats` uvádza `indexPath` a
  `indexNote` (index sa číta z `JUDIKATY_DATA_DIR`, inak z `.cache/judiciary` v pracovnom
  adresári procesu).
- **Príznak procesného osudu rozlišuje „review" od „mention".** Vo vzorke citačných
  vzťahov bola cieľová značka vo výroku citujúceho rozhodnutia len v 2,4 % prípadov —
  server preto citáciu nehlási ako preskúmanie. Chýbajúci príznak znamená „nevieme",
  nie „platí".
- **Väčšina citačných vzťahov nemá zistený výrok** a hlási sa ako `mention` — index sa
  nedopĺňa odhadom.
- **Výrok z textu je odhad, nie fakt.** Zistí sa len z výroku citujúceho rozhodnutia: zo
  slovesa v prítomnom čase („zrušuje“, „mení“, „potvrdzuje“, „odmieta“, „zamieta“,
  „zastavuje“, „nevyhovuje“) a pri ÚS z výroku o porušení práva („porušené bolo/neboli“).
  Minulý čas v odôvodnení („zrušil“) je opis skoršieho konania, nie zásah. Takéto výsledky
  nesú `textEstimate: true`. Pri porovnaní so štítkami modelu (10/2026) sa zhodli v 95 % (NS),
  77 % (ÚS) a 82 % (ostatné súdy). Vzťahy uložené v indexe pred opravou z 10/2026 ešte môžu
  niesť starý odhad — preto ich výstup tiež označuje ako odhad.
- **Procesný osud sa páruje len podľa spisovej značky, bez súdu.** Rovnaká značka býva na
  viacerých krajských či okresných súdoch (napr. `5Co/1/2020` je na KS Žilina, Trenčín aj
  Nitra). Ak výstup obsahuje `ambiguityNote`, nájdené väzby sa môžu týkať iného súdu.
- **`total` pri `find_decisions_by_law` pre NS** sa počíta len z obmedzenej vzorky
  kandidátov; čítaj `coverageNotes` (kompaktný výstup ich od 10/2026 vracia tiež).
- **Pokrytie nižších súdov je oportunistické.** Staršie rozhodnutia nie sú rovnomerne
  dostupné ako plný text.
- **Bežné vyhľadávanie beží naživo.** `search_decisions` a dohľadanie rozhodnutia idú do
  databáz súdov; lokálny index (ak existuje) slúži na fulltext, vzťahy a rýchlejšie čítanie.

## Autorizácia

Vzdialený HTTP transport je OAuth-only, s authorization-code flow, PKCE a jednorazovým
súhlasom po prihlásení. Lokálne stdio beží bez autentifikácie a bez OAuth premenných.
Repozitár neobsahuje predvolenú remote URL ani prihlasovacie údaje; tie spravuje
operátor mimo Gitu.

## Inštalácia v LAWOSS

Pribalený lokálny runtime a CLI vyžadujú Node.js 22.14+ a npm. Prvý štart nainštaluje uzamknuté závislosti; ďalšie štarty použijú vyrovnávaciu pamäť. Podrobnosti a obmedzenia sú v README pluginu.
