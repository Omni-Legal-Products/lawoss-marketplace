---
name: nssud-sk
description: Vyhľadá rozhodnutia Najvyššieho správneho súdu SR v oficiálnom portáli a sprístupní text rozhodnutia. Použi pri zisťovaní slovenskej správnej judikatúry alebo overovaní konkrétnej spisovej značky NSS SR.
---

# Najvyšší správny súd SR

1. Zavolaj `search_decisions` s konkrétnou spisovou značkou alebo vecným dotazom. Podľa potreby pridaj rozsah dátumov a zahrň oficiálnu Zbierku.
2. Pre právny záver načítaj `get_decision_text` s URL z výsledku. Pri dlhom texte pokračuj podľa `start_char`. Pri nenájdení presnej značky skús tvar bez medzier alebo vecný dotaz.
3. Pri citácii uveď súd, spisovú značku, dátum a ECLI podľa výsledku. Rozlišuj rozhodnutia zo Zbierky a mimo nej. Krátkodobé adresy PDF nepouži ako jediný identifikátor rozhodnutia.
4. Výpadok zdroja uveď ako výpadok. Prázdny výsledok vyhľadávania sám osebe nepreukazuje, že rozhodnutie neexistuje.
