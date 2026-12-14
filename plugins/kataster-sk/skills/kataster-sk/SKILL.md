---
name: kataster-sk
description: Slovenský kataster nehnuteľností cez lokálny MCP. Použi na katastrálne územia, parcely registra C/E, stavby na parcele, vlastníkov, listy vlastníctva (LV), ich porovnanie, adresy, tematické vrstvy, správy a mapové exporty.
---

Začni identifikáciou územia cez `kataster_ku`. Pri podobných názvoch potvrď obec, okres a kód katastrálneho územia. Zisti register C alebo E a parcelné číslo. Pri dvojici súradníc skontroluj poradie podľa schémy nástroja. `kataster_parcela` určí geometriu a výmeru. Pri konkrétnej adrese použi `kataster_adresa` a pri viacerých zhodách potvrď kandidáta. Uveď zdroj polohy a odlíš výsledok od potvrdenia v LV.

Vlastníkov jednej konkrétnej parcely zistí `kataster_vlastnici`. Pri otázke o stavbe vyžiadaj jej detail, rozlíš LV pozemku a LV stavby. Pri bytovom dome priraď vlastníka k bytu z výpisu, ktorý používateľ dodal. Pre tematické vrstvy (napríklad BPEJ, záplavy alebo ochranu prírody) použi `kataster_vrstvy`. Pre skupinu už zadaných parciel použi `kataster_skupina`.

`kataster_mapa` ukladá výstup lokálne. Vyber PNG na obrázok, HTML na interaktívnu mapu, GeoJSON alebo KML na ďalšie spracovanie. Pridaj odkaz na vytvorený súbor a uveď podklad podľa odpovede. Pre QGIS vyber `qgis` a odovzdaj celý ZIP. DXF pre CAD používa S-JTSK. Historické ortofoto vyber parametrom `cyklus` pre PNG alebo HTML a upozorni na dnešné hranice parciel. `kataster_suradnice` slúži na orientačný prevod súradníc, `kataster_profil` na výškový profil.

Parcely v obdĺžniku alebo polygóne vyber cez `kataster_oblast` (do 4 km² a 5 000 parciel, CSV zoznam do 100 položiek). Výsledok neobsahuje vlastníkov. Pre súhrn pozemku v HTML alebo Markdown použi `kataster_sprava`. Vlastníkov zahrň len na výslovnú žiadosť. Pri vrstvách `upn`, `geologia`, `voda` a `siete` rozlíš zistenia a nedostupné zdroje, zachovaj uvedené licencie vrátane obmedzenia CC BY-NC pri digitálnych plánoch obcí. Nevyslovuj verdikt o možnosti výstavby.

Na výpis si vyžiadaj odkaz z `kataster_lv`. Používateľ si výpis otvorí na portáli a uloží ako HTML alebo PDF. `kataster_lv_import` použi na jeho žiadosť s cestou k súboru dostupnou lokálnemu serveru. V odpovedi uveď číslo LV, katastrálne územie, dátum údajov, rozsah a chýbajúce časti. Absenciu tiarch možno uviesť iba pri prečítanej časti C s výslovným negatívnym údajom a len pre rozsah dodaného výpisu. Prázdna alebo chýbajúca časť C znamená, že ťarchy zostávajú neoverené.

Pri porovnaní dvoch importov skontroluj dátumy, druh a rozsah oboch dokumentov. Vysvetli pole `zmeny` len v porovnateľných častiach. Pri `tarchy_neporovnane` ani pri neúplnom LV nevyvodzuj z `bez_zmien`, že sa nezmenili ťarchy. `sledovanie_zmien` je návod na službu ÚGKK, server sám zmeny nesleduje.

Pri hľadaní podľa osoby dá `kataster_osoba_navod` návod na ručné vyhľadanie. `kataster_osoba_prehlad` zahŕňa iba už importované výpisy, takže v odpovedi pomenuj rozsah podkladov. Rešpektuj CAPTCHA, spoločné obmedzenie dotazov na vlastníkov a prípadnú blokáciu portálu. Kontrolu spojenia a kvóty vybaví `kataster_status` bez dopytu na portál. Uvádzaj zdroje, dátum údajov a upozornenia nástroja.
