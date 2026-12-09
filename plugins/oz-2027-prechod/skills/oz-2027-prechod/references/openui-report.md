# OpenUI prehľad porovnania OZ

Po overení právnej otázky si nástrojom `view_catalog` načítaj aktuálny katalóg. Ak obsahuje šablónou použité komponenty, odošli jeden `view_create` s `input`: `version: 1`, `mode: "report"`, `catalog: "legalwork-1"`, `title` podľa otázky, `program` ako čistý OpenUI Lang, `queries: {}`, `datasets` podľa pravidiel nižšie a `fallbackMarkdown` s tým istým záverom, porovnaním a citáciami. Ak potrebný komponent v katalógu chýba, vráť textový výstup. Nástroj vytvára neuložený náhľad, ktorý môže uložiť používateľ.

## Rozloženie

- Prvý blok odpovie, ktoré právo sa použije, z akého prechodného pravidla a pod akou podmienkou. Pri neurčenom režime premenuj titulok na „Rozhodné právo zatiaľ neurčené“ a použi tón `warning`.
- Dve rovnocenné karty ukážu staršie a novšie znenie tej istej otázky. Podtitul každej uvádza predpis a dátum verzie. Pri vyhlásenom budúcom znení to napíš priamo v podtitule. Ak verzia nie je overená, ukáž „Verzia neoverená“ bez odkazu a použi prázdny zoznam. Pri viacerých otázkach zoskup súvisiace ustanovenia v rovnakom poradí v oboch kartách.
- „Vecný rozdiel“ pomenuje rozdiel v právnych podmienkach alebo následku a uvedie mieru korešpondencie podľa skillu. Ak chýba text alebo rozhodujúci dátum, namiesto rozdielu uveď, čo treba overiť. Týmto spôsobom označ každú neistú otázku, aj keď ostatné otázky majú oporu.
- „Rozhodné dátumy“ zoradia udalosti v čase, označia údaje prevzaté iba zo zadania a pridajú prechodný bod s citáciou. „Čo ešte overiť“ uvedie iba otvorené otázky, ktoré môžu zmeniť záver, a údaj alebo doklad potrebný na ich uzavretie.

## Dátové väzby

- `older` a `newer` majú riadky `{title, detail, href?}`. V `title` uveď paragraf, odsek a krátky názov. V `detail` stručne vysvetli právnu podmienku alebo následok. Ak je rozhodujúca konkrétna formulácia, pridaj krátky presný citát z overeného znenia. Pri viacerých otázkach doplň do názvu aj otázku.
- `chronology` používa `{title, detail?, href?}`, stav skutkového údaja píš do `detail`. Prechodné pravidlo môže mať vlastný riadok s presnou citáciou aj vtedy, keď dátum skutku ešte chýba.
- `review` používa `{title, detail?}`, napríklad fakt na overenie a doklad, ktorý ho môže potvrdiť.
- Každá množina má `rows`, `total` (počet výsledných riadkov), `revision` (identifikátor tejto snímky), `asOf` (čas overenia v milisekundách od epochy) a `truncated: false`. Prázdne množiny majú `rows: []` a `total: 0`.
- Pre externý prameň vlož do `href` presnú overenú HTTPS adresu časového znenia z oficiálneho zdroja. Odkaz na konkrétny paragraf použi, ak je overený aj jeho fragment. Ak je potvrdená len adresa celého znenia, uveď ju a spresni odsek v názve. Do jednej karty daj samostatný riadok pre každé citované ustanovenie. Citácie ani odkazy netvor z neoverených kandidátov.

## Šablóna

Prispôsob vety a podtitulky písané veľkými písmenami. Dynamický obsah vkladaj ako údaje alebo ako bezpečne zapísaný reťazec. V programe ponechaj len relevantné časti. Ak nie sú otvorené otázky, vypusť príslušnú kartu aj väzbu. Ak nemáš k dispozícii nástroje OpenUI, použi textový výstup skillu.

```openui
older = Query("data", {name:"older"}, {rows:[],total:0})
newer = Query("data", {name:"newer"}, {rows:[],total:0})
chronology = Query("data", {name:"chronology"}, {rows:[],total:0})
review = Query("data", {name:"review"}, {rows:[],total:0})
root = Stack([
  Heading("TÉMA PRÁVNEJ OTÁZKY", 1),
  Callout("Rozhodné právo", "STRUČNÝ PODMIENENÝ ZÁVER S USTANOVENÍM", "info"),
  Stack([
    Card("Starý Občiansky zákonník", [ActionList(older.rows, "Prameň k starému zneniu nebol overený.")], "VERZIA STARŠIEHO PREDPISU"),
    Card("Nový Občiansky zákonník", [ActionList(newer.rows, "Prameň k novému zneniu nebol overený.")], "VERZIA NOVŠIEHO PREDPISU")
  ], 2),
  Callout("Vecný rozdiel", "HLAVNÝ VECNÝ ROZDIEL A ISTOTA KOREŠPONDENCIE", "neutral"),
  Stack([
    Card("Rozhodné dátumy", [ActionList(chronology.rows, "Chýbajú rozhodujúce dátumy.")]),
    Card("Čo ešte overiť", [ActionList(review.rows)])
  ], 2),
  Text("DÁTUM OVERENIA ZDROJOV. Pred použitím záveru musí advokát potvrdiť rozhodujúce údaje a právny režim.")
])
```
