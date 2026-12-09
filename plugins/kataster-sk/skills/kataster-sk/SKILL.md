---
name: kataster-sk
description: Slovenský kataster nehnuteľností cez lokálny MCP. Použi na katastrálne územia, parcely registra C/E, stavby na parcele, vlastníkov, listy vlastníctva (LV), ich import a mapové exporty.
---

Začni identifikáciou územia cez `kataster_ku`. Pri podobných názvoch potvrď obec, okres a kód katastrálneho územia. Zisti register C alebo E a parcelné číslo. Pri dvojici súradníc skontroluj poradie podľa schémy nástroja. `kataster_parcela` určí geometriu a výmeru. Pri odvodení parcely z adresy uveď zdroj polohy a odlíš výsledok od potvrdenia v LV.

Vlastníkov jednej konkrétnej parcely zistí `kataster_vlastnici`. Pri otázke o stavbe vyžiadaj jej detail, rozlíš LV pozemku a LV stavby. Pri bytovom dome priraď vlastníka k bytu z výpisu, ktorý používateľ dodal. Pre tematické vrstvy (napríklad BPEJ, záplavy alebo ochranu prírody) použi `kataster_vrstvy`. Pre skupinu už zadaných parciel použi `kataster_skupina`.

`kataster_mapa` ukladá výstup lokálne. Vyber PNG na obrázok, HTML na interaktívnu mapu, GeoJSON alebo KML na ďalšie spracovanie. Pridaj odkaz na vytvorený súbor a uveď podklad podľa odpovede. Verzia 0.3.1 podporuje tieto štyri formáty.

Na výpis si vyžiadaj odkaz z `kataster_lv`. Používateľ si výpis otvorí na portáli a uloží ako HTML alebo PDF. `kataster_lv_import` použi na jeho žiadosť s cestou k súboru dostupnou lokálnemu serveru. V odpovedi uveď číslo LV, katastrálne územie, dátum údajov, rozsah a chýbajúce časti. Absenciu tiarch možno uviesť iba pri prečítanej časti C s výslovným negatívnym údajom a len pre rozsah dodaného výpisu. Prázdna alebo chýbajúca časť C znamená, že ťarchy zostávajú neoverené.

Pri hľadaní podľa osoby dá `kataster_osoba_navod` návod na ručné vyhľadanie. `kataster_osoba_prehlad` zahŕňa iba už importované výpisy, takže v odpovedi pomenuj rozsah podkladov. Rešpektuj CAPTCHA, spoločné obmedzenie dotazov na vlastníkov a prípadnú blokáciu portálu. Kontrolu spojenia a kvóty vybaví `kataster_status` bez dopytu na portál. Uvádzaj zdroje, dátum údajov a upozornenia nástroja.
