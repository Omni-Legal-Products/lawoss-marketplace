---
name: kataster-sk
description: Slovenský kataster nehnuteľností cez lokálny MCP. Použi na katastrálne územia, parcely registra C/E, stavby na parcele, vlastníkov, byty podľa mena cez CICA, listy vlastníctva (LV), ich porovnanie, adresy, tematické vrstvy, správy a mapové exporty.
---

Začni identifikáciou územia cez `kataster_ku`. Pri podobných názvoch potvrď obec, okres a kód katastrálneho územia. Zisti register C alebo E a parcelné číslo. Pri dvojici súradníc skontroluj poradie podľa schémy nástroja. `kataster_parcela` určí geometriu a výmeru. Pri konkrétnej adrese použi `kataster_adresa` a pri viacerých zhodách potvrď kandidáta. Uveď zdroj polohy a odlíš výsledok od potvrdenia v LV.

Vlastníkov jednej konkrétnej parcely zistí `kataster_vlastnici`. Pri otázke o stavbe vyžiadaj jej detail, rozlíš LV pozemku a LV stavby. Pri bytovom dome rozhoduje zápis ku konkrétnej jednotke. Pre tematické vrstvy (napríklad BPEJ, záplavy alebo ochranu prírody) použi `kataster_vrstvy`. Pre skupinu už zadaných parciel použi `kataster_skupina`.

### Byt podľa mena cez prehliadač

Ak poznáš adresu a meno, číslo bytu ani LV od používateľa vopred nežiadaj. V registri adries zisti súpisné číslo domu, vchod a príslušné územie. Cez bežné rozhranie [CICA](https://cica.vugk.sk/) zvoľ vyhľadávanie podľa súpisného čísla, okres a obec. Otvor zoznam domov, porovnaj číslo aj katastrálne územie a vytvor výpis pre správny LV. Pri CAPTCHA nechaj overenie na používateľa. Pri blokácii zastav dotazy.

V časti B hľadaj celé meno aj v poradí priezvisko a krstné meno. Pre každú zhodu prečítaj hlavičku príslušného bytu, vchod, poschodie, číslo bytu, poradové číslo vlastníka a jeho podiel. Viac riadkov môže patriť jednému bytu. Podiel na dome a pozemku uveď oddelene. Menovcov a spoločné vlastníctvo manželov posúď osobitne. Skrátený zoznam pri parcele nedokazuje, že osoba byt nevlastní.

Porovnaj ťarchy v detaile bytu a záverečnú súhrnnú časť C. Priraď len presné poradové číslo z časti B a osobitne skontroluj zápisy platné na celý dom či pozemok. Zachovaj aj záznamy uvedené iba v súhrne. Pri nejasnom priradení alebo skrátení výpisu označ kontrolu za neúplnú. Uveď čas platnosti údajov a informatívny charakter výpisu. Do výstupu nezaraď osobné údaje susedov. CICA sa číta cez prehliadač mimo lokálneho MCP. Ak prehliadač chýba, použi dostupné listiny a uveď, čo zostalo neoverené.

### Ďalšie úlohy

`kataster_mapa` ukladá výstup lokálne. Vyber PNG na obrázok, HTML na interaktívnu mapu, GeoJSON alebo KML na ďalšie spracovanie. Pridaj odkaz na vytvorený súbor a uveď podklad podľa odpovede. Pre QGIS vyber `qgis` a odovzdaj celý ZIP. DXF pre CAD používa S-JTSK. Historické ortofoto vyber parametrom `cyklus` pre PNG alebo HTML a upozorni na dnešné hranice parciel. `kataster_suradnice` slúži na orientačný prevod súradníc, `kataster_profil` na výškový profil.

Parcely v obdĺžniku alebo polygóne vyber cez `kataster_oblast` (do 4 km² a 5 000 parciel, CSV zoznam do 100 položiek). Výsledok neobsahuje vlastníkov. Pre súhrn pozemku v HTML alebo Markdown použi `kataster_sprava`. Vlastníkov zahrň len na výslovnú žiadosť. Pri vrstvách `upn`, `geologia`, `voda` a `siete` rozlíš zistenia a nedostupné zdroje, zachovaj uvedené licencie vrátane obmedzenia CC BY-NC pri digitálnych plánoch obcí. Nevyslovuj verdikt o možnosti výstavby.

Na výpis si vyžiadaj odkaz z `kataster_lv`. Používateľ si výpis otvorí na portáli a uloží ako HTML alebo PDF. `kataster_lv_import` použi na jeho žiadosť s cestou k súboru dostupnou lokálnemu serveru. V odpovedi uveď číslo LV, katastrálne územie, dátum údajov, rozsah a chýbajúce časti. Absenciu tiarch možno uviesť iba pri prečítanej časti C s výslovným negatívnym údajom a len pre rozsah dodaného výpisu. Prázdna alebo chýbajúca časť C znamená, že ťarchy zostávajú neoverené.

Pri porovnaní dvoch importov skontroluj dátumy, druh a rozsah oboch dokumentov. Vysvetli pole `zmeny` len v porovnateľných častiach. Pri `tarchy_neporovnane` ani pri neúplnom LV nevyvodzuj z `bez_zmien`, že sa nezmenili ťarchy. `sledovanie_zmien` je návod na službu ÚGKK, server sám zmeny nesleduje.

Pri hľadaní podľa osoby dá `kataster_osoba_navod` návod na ručné vyhľadanie. `kataster_osoba_prehlad` zahŕňa iba už importované výpisy, takže v odpovedi pomenuj rozsah podkladov. Rešpektuj CAPTCHA, spoločné obmedzenie dotazov na vlastníkov a prípadnú blokáciu portálu. Kontrolu spojenia a kvóty vybaví `kataster_status` bez dopytu na portál. Uvádzaj zdroje, dátum údajov a upozornenia nástroja.
