# Warder Evolution – bezpečná retencia vydaní

**Aktualizácia vlastníka 30. 12. 2026:** V bežnej distribúcii a v aktuálnom strome ponechávať najnovšie ostré vydanie a najviac dve predchádzajúce ostré vydania. TEST/RC nie sú ostré verzie. Chránia sa živé aktualizačné odkazy, funkčný návrat, originálne zdroje, schválené grafiky, manifesty dát, zdrojové testy, používateľské súbory a Git história/tagy. Samostatné dátové Releases sa nikdy neprerezávajú podľa veku softvéru.

## FullHDGlass

- Aktuálne stabilné inštalačné IPK v `main/packages/`: **1.0.154, 1.0.152, 1.0.151** s presnými SHA-256 súbormi z vydaní. Podpísaný runtime sa aktualizuje nezávisle (aktuálne 1.0.166).
- **Aktívna výnimka 1.0.18:** `main/update.json` stále ponúka migračný bootstrap zo starej opkg identity. Tento balík, SHA-256 aj feed ostávajú nedotknuté.
- **TEST kanál ukončený:** `main/update-test.json` neponúka balík (status retired). Historická vetva `warder-modernization-work` už neexistuje, preto starý testovací IPK 1.0.72 a jeho checksum nemajú aktívnu aktualizačnú cestu. Historické skúšobné menu archívy TEST209–TEST221 sa odstránia len z aktuálneho stromu; aktívne `FINAL-221` (small), `FINAL-WARDER-AUDITED-20261117` (big) a `FINAL-221` (big, zdroj publikátora) zostávajú.
- Autoritatívna príprava a podpis aktuálnych vydaní patria do Trezoru; verejný starší zdrojový snapshot nie je aktuálny balík. Kontrola vydania používa platný stabilný feed, skutočný IPK (control identita/verzia a SHA-256), nemenné Release assety a zhodu signovaných metadát. Bez zostavenia IPK.

Pri ďalšom riadnom schválenom vydaní zachováva `tools/retain-fullhdglass-stable.py` najnovšie tri dostupné stabilné verzie, aktívne feedy a migračný bootstrap. Nemení históriu, tagy ani GitHub Releases. Vydanie sa nevykonáva pri dátovej alebo údržbovej zmene. Vydávací systém Trezoru spravuje retenciu softvérových GitHub Releases oddelene od aktuálnych RAW IPK kópií.

Staršie GitHub Releases / TEST artefakty sa mažú iba po nezávislej kontrole aktívnych feedov, závislostí a možnosti obnovy. Každú výnimku zdôvodni a neodstraňuj živú aktualizačnú cestu. Predchádzajúce audity a dôkazy sú historickými záznamami, nie dôvodom na zachovanie zastaraných testovacích distribučných kópií.
