# OZ 2027: návrh zobrazenia LAWOSS

Podklad k revízii PR #50 v tomto repozitári, posudzovaná verzia `db2427ee3ef9e851d58e0aebd17c09fc2d518868`, 9. 12. 2026.

Ide o vizuálny návrh so syntetickým prípadom. Nie je implementáciou OpenUI v produkte ani dokladom schválenia alebo vydania pluginu. Ukážka zobrazuje režim posúdenia konkrétneho prípadu; nový všeobecný porovnávací režim ešte treba navrhnúť podľa požiadaviek v komentári PR.

![Navrhované zobrazenie](concept-desktop.png)

Stiahnite `concept.html` cez tlačidlo Download raw file a otvorte ho v prehliadači. Je samostatný: logo a štýly sú vložené priamo. Nepotrebuje server ani inštaláciu. Odkazy na právne zdroje otvárajú oficiálny Slov-Lex.

Použité sú existujúce logo a dizajnové tokeny LAWOSS z produktového commitu `951f52dea694e28f8e03376214d7580a32c2c8ed`. Screenshot používa IBM Plex Sans z aplikácie. Prenosné HTML font neobsahuje; ak IBM Plex Sans nie je nainštalovaný, použije systémové písmo. V produkte treba použiť existujúcu typografiu LAWOSS.

Právny obsah ukážky je pracovný podklad k vizuálu. Záver závisí od označených predpokladov. Pri implementácii sa obsah musí vždy načítať cez pripojené konektory LAWOSS a znovu overiť pre posudzovaný prípad.
