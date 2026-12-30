# FullHDGlass

Modern continuation and evolution of the FullHDGlass Enigma2 skin, maintained by **Warder**.

## Aktuálne stabilné vydanie

**FullHDGlass 1.0.168** (podpísaná prírastková aktualizácia, generácia 16) · [Základný podpísaný IPK 1.0.154](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/releases/latest).

Kontrola aktualizácií zobrazuje aktívnu podpísanú verziu skinu, nie staršiu verziu IPK. Bez nového IPK.

Opravené zobrazenie názvu, položky a hodnoty na OLED displeji v nastaveniach nového OpenATV. Vzhľad, ostatné systémy a základný IPK zostávajú nezmenené.

## Installation

[New installation: download the signed base IPK 1.0.154](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/releases/latest).

Existing supported installations: **Settings → Update → OK** (Nastavenia → Aktualizácia → OK). Signed runtime updates do not need a new IPK. All in One remains separate from individual download selections.

Názvy siedmich krajín DTT sa zobrazujú podľa zvoleného jazyka rozhrania. Sedem vlajkových ikon vrátane Talianska, výbery a dátový katalóg zostávajú nezmenené.

DAB: vyberajú sa nainštalované pozície. Prenesie sa jeden úplný archív ZIP zvoleného klasického štýlu (Transparent, Black, White alebo Mirror; 220 × 132), z ktorého sa nainštalujú vybrané pozície. Samostatný IPK netreba.

Radio behavior is based on receiver-confirmed test250: DVB/AAC, RDS, DAB and WDR, physical TV/OpenWebif parity, transparent equalizer, and opaque black radio channel selection with an image preview. Temporary diagnostics are retired on upgrade. The current signed runtime is recorded in the [runtime manifest](update/runtime/manifest.json); update-production.json records the unchanged base IPK. update-test.json is retired (0.0.0); update.json retains the required legacy migration bridge.


## Čo skin dokáže

FullHDGlass je skin, teda vzhľad rozhrania Enigma2. Mení obrazovky, ktoré používaš pri sledovaní televízie, výbere stanice alebo čítaní programu. Pôvodný modrý sklenený štýl skinu zostáva zachovaný.

- **Prispôsobenie obrazoviek** | Vyberieš si informačnú lištu, sadu ikon a rozloženie menu. Pri sledovaní môžeš mať prehľad o aktuálnej relácii alebo si otvoriť technické údaje služby, napríklad rozlíšenie, signál či dátový tok tam, kde ich prijímač dokáže zmerať.
- **Program viacerých staníc** | V jednoduchom alebo grafickom EPG si pozrieš, čo ide teraz a čo nasleduje. Multi EPG zobrazuje program viacerých staníc naraz. Pri vybranej relácii môžeš otvoriť rozšírený popis, ak ho poskytuje programový zdroj.
- **Logá, rádio a ďalšie zobrazenia** | Z integrovaného katalógu môžeš doplniť podporované picony staníc a poskytovateľov. Skin má aj vlastné obrazovky rádia a počasia. Obaly, údaje o skladbe a texty piesní sa zobrazia podľa zdroja a možností prijímača a systému Enigma2.

<details>
<summary>English</summary>

FullHDGlass is a skin for the Enigma2 interface. It changes the screens you use to watch TV, choose a channel or read the programme guide. It retains the original blue glass style.

- **Make the interface yours** | Choose an infobar, icon set and menu layout. While watching, you can check what is on or open service details such as resolution, signal or bitrate where the receiver can measure them.
- **See what is on across channels** | Use the standard or graphical EPG to see what is on now and what comes next. Multi EPG shows the schedules of several channels together. Open a longer programme description where the guide data includes it.
- **Channel logos, radio and other views** | Use the built-in catalogue to add supported channel and provider logos. The skin also includes its own radio and weather views. Cover art, track information and lyrics depend on the source, receiver and Enigma2 image.

</details>

<details>
<summary>Deutsch</summary>

FullHDGlass ist ein Skin für die Enigma2-Oberfläche. Er verändert die Ansichten für Fernsehen, Senderwahl und Programmübersicht. Der ursprüngliche blaue Glasstil bleibt erhalten.

- **Oberfläche anpassen** | Wähle Infoleiste, Symbolsatz und Menüaufbau. Beim Fernsehen kannst du die laufende Sendung oder technische Daten wie Auflösung, Signal und Bitrate aufrufen, soweit der Receiver diese Werte ermittelt.
- **Programm mehrerer Sender** | Im einfachen oder grafischen EPG siehst du laufende und folgende Sendungen. Multi EPG stellt die Programme mehrerer Sender nebeneinander dar. Ausführliche Sendungsbeschreibungen lassen sich öffnen, wenn die EPG-Daten sie enthalten.
- **Senderlogos, Radio und weitere Ansichten** | Über den integrierten Katalog lassen sich unterstützte Sender- und Anbieterlogos ergänzen. Zum Skin gehören auch eigene Radio- und Wetteransichten. Cover, Titeldaten und Liedtexte hängen von Quelle, Receiver und Enigma2-Image ab.

</details>

<details>
<summary>Русский</summary>

FullHDGlass — это скин интерфейса Enigma2. Он меняет экраны просмотра ТВ, выбора канала и программы передач, сохраняя исходный стиль синего стекла.

- **Настройка интерфейса** | Выбери инфобар, набор значков и расположение меню. Во время просмотра можно открыть сведения о передаче или технические данные канала: разрешение, сигнал и битрейт, если ресивер их измеряет.
- **Программа нескольких каналов** | Обычный или графический EPG показывает текущие и следующие передачи. Multi EPG выводит расписания нескольких каналов вместе. Подробное описание доступно, если оно есть в данных программы.
- **Логотипы, радио и другие экраны** | Встроенный каталог позволяет добавить поддерживаемые логотипы каналов и провайдеров. У скина есть отдельные экраны радио и погоды. Обложки, данные о композициях и тексты зависят от источника, ресивера и сборки Enigma2.

</details>

[Produktová stránka, galéria a návody](https://warder-evolution.eu/fullhdglass.html)

## Project status

This repository is the official home of **FullHDGlass**.

The project preserves the character, approved graphics and visual identity of FullHDGlass while modernizing its internals for current Enigma2 environments.

### Current development work

- Python 3 compatibility and cleanup
- safer installation and removal scripts
- modernization of weather services
- repair of missing menu graphics
- cleanup of obsolete and legacy code
- compatibility work for current Enigma2 images

## Origins and credits

**FullHDGlass - Warder Evolution** is based on the original **FullHDGlass** Enigma2 skin created by **Shamann**.

Full credit and thanks belong to **Shamann** for creating the original FullHDGlass project, its design and the foundation on which this continuation is built.

Warder Evolution continues, maintains and modernizes that work for current Enigma2 environments. It does **not** claim authorship of Shamann's original work. Original authorship and credits are preserved and respected.

Shamann's Sat-Universe profile: https://www.sat-universe.com/index.php?members/shamann.48129/

## Versioning

The Warder Evolution branch starts a new release line at **1.0** rather than continuing the original FullHDGlass version numbering.

The historical receiver recovery baseline is **1.0.15**; the current offered settings release is recorded in update-production.json. The 1.0.4 extraction and GOLDEN archive are historical origins, not the current backup.

## Protected project rules

Approved graphics, GUI structure, layout, dimensions, positions and visual identity are **LOCKED**. They must not be redesigned, rearranged, regenerated, renamed or "optimized" without explicit approval.

New work must adapt to the approved FullHDGlass visual structure rather than changing that structure merely for convenience.

Legacy/runtime compatibility identifiers containing `17` are not cosmetic branding and must remain unchanged unless a deliberate future migration is explicitly designed and tested. The explicitly approved package-name migration is documented in docs/PACKAGE-TRANSITION.md; the package-manager identifier is now `enigma2-plugin-skins-fullhdglass-warder-evolution`. Preserved runtime identities include `hd_glass17`, `setupGlass17`, `g17_setup_pict`, `extraScreens17` and `/etc/enigma2/skin_user-hdg17.xml`.

Original authorship must not be erased or globally replaced with Warder branding. Warder branding applies to the continuation and new Warder Evolution work.

## Development

Maintained and evolved by **Warder** as **FullHDGlass - Warder Evolution**.

Detailed recovery state and binding rules are maintained in `docs/PROJECT-CHECKPOINT.md`.

Release 1.0.7 also includes approved Seznam TV HD white and black picons in the complete 23.5E downloads and pins the downloader to their updated catalogue.

Release 1.0.9 fixes incomplete Canal+ downloads: SK contains 226 picons and CZ 231 in each of the transparent, white and black styles. All packages preserve the existing approved PNG bytes and have been tested with the actual skin installer.

Release 1.0.9 also includes approved Televizia Osem transparent, white and black picons in the complete 23.5E downloads and pins the downloader to their updated catalogue.

Release 1.0.10 fixes stale Python bytecode surviving upgrades, so the downloader uses the current pinned catalogue after GUI restart. Package failures now show their actual reason. The real 23.5E black downloader and selective PNG replacement have been exercised.

Release 1.0.11 uses the seven explicitly approved black PNGs from the full 23.5E package in both Canal+ packages. The black SK package contains 228 PNGs and CZ 231; the other colour packages are preserved.

Release 1.0.12 replaces the four approved Canal+ channel picons in all three styles in both Canal+ packages and adds them to the complete 23.5E packages (762 PNGs per style). The radio baseline and MASTER templates are preserved.

Release 1.0.13 follows the current approved main channel-picon catalogue at each download. Future channel-picon content changes need only archive/catalogue publication, without another IPK. Source, redirect, size and SHA-256 checks remain enabled. See [picon update policy](docs/PICON-CATALOG-UPDATES.md).

Release 1.0.14 connects the supplied original 50x30, 220x132 and 400x240 position sets through the live catalogue. Existing PNGs take precedence, especially at 16.0E and 23.5E.

Release 1.0.15 removes the six unsupported picon positions and their legacy download selectors. All 45 supported satellite positions, existing picons and receiver-confirmed radio graphics remain unchanged.

## Current recovery and offline backups

Use [PROJECT-CONTINUITY.md](PROJECT-CONTINUITY.md) for the current state and [backup/restore instructions](docs/BACKUP-RESTORE.md) for set `warder-backups-20261023`. Historical checkpoint entries do not override the current release or live publication catalog.

## ASA DE picons — corrected scope, 27 October 2026

ASA DE belongs **only to standalone DAB and the nine complete 23.5E archives** (three sizes × three backgrounds). Per the owner's correction it is excluded from Canal+ SK/CZ, legacy Skylink and complete 19.2E packages. Those 30 archives are restored byte-for-byte to their exact pre-ASA versions; their 51 public parts were verified by size and SHA256, and all 36 current receiver plans passed. Every other station picon is preserved. The complete 23.5E ASA archives and standalone DAB (52 labels / 82 references) remain unchanged. The publisher enforces the restricted selector list in the [source approval](https://github.com/Evolution-by-Warder/PiconHub-Warder-Evolution/blob/main/picons/DAB/asa/approval.json). [Current publication evidence](assets/warder/asa-radio-publication.json). No IPK update is required.


Internet-radio cover integration: [design and provenance](docs/RADIO-STREAM-METADATA.md) · [verification](docs/RADIO-STREAM-VERIFICATION.json). HDF Radio installation is not required. The 22 metadata tests and full release CI passed; live receiver confirmation remains pending.


## IPTV SK/CZ radio — 1.0.36

Shared with PiconHub 0.1.30: 247 programme picons, 263 exact reference PNGs per variant, three sizes × three styles. Refreshed bouquet: 321 entries (88 SK, 233 CZ), with audio samples confirmed for 286 selected URLs; 74 entries still lack suitable verified picons. [Bouquets and coverage](https://github.com/Evolution-by-Warder/PiconHub-Warder-Evolution/tree/main/picons/IPTV-SK-CZ). All nine shared modules are byte-identical in both published IPKs. [Verification](docs/IPTV-SK-CZ-1.0.36.json).


Dátové doplnenie 28.10.2026 (r2): 247 položiek s piconmi / 263 referencií v každom z deviatich variantov, 74 zatiaľ bez vhodného overeného piconu. Overené Radia.sk, Radia.cz a MyOnlineRadio.cz aj dodané originály. Všetkých deväť verejných archívov a obrázkov prešlo kontrolou; aktuálne dáta sa stiahnu opätovným výberom IPTV rádiá SK/CZ. Verzie IPK sa nemenia. [Zdroje a zhodovanie](https://github.com/Evolution-by-Warder/PiconHub-Warder-Evolution/blob/main/picons/IPTV-SK-CZ/catalog/followup-sources.json).

## Tiché obnovenie Warder Radio Streams (1.0.37)

Existujúci spravovaný rádio bouquet sa raz týždenne obnoví z nášho Gitu bez hlášok a reštartu. Na začiatku zostávajú naše SK/CZ stanice, ostatné krajiny obnovuje samostatný týždenný GitHub workflow. Sťahovanie beží mimo GUI; kontroluje sa SHA256 a pri chybe zostáva starý zoznam. [Rozsah a správanie](docs/CURRENT-RELEASE.md).

## Rádio s textami piesní — 1.0.39

Schválené rozloženie s kompaktným obalom a natívnym panelom textu je súčasťou produkčnej verzie. SuperMusic v TEST13 bol potvrdený na prijímači; výsledky a limity vyhľadávania sú uložené v [overení](docs/RADIO-SUPERMUSIC-TEST13.md).


Dátová aktualizácia piconov 29.10.2026: 27 schválených grafík, 63 živých balíkov v troch veľkostiach a prevedeniach. [Zmeny a overenie](docs/PICON-DATA-UPDATES.md). Aktualizácia dát nemení verziu skinu ani IPK.

Dátové doplnenie 30.10.2026: schválené D1 (Magenta Sport League 1–4) je aktívne v 18 spoločných balíkoch 9°E/13°E. Spolu A/B/C/D: 31 grafík, 93 originálov v 63 živých balíkoch. [Overenie a inštalácia](docs/PICON-DATA-UPDATES.md). Nový IPK netreba; príslušné dáta stiahnite znova v režime nahradenia.

Názov IPK od 30.10.2026: `enigma2-plugin-skins-fullhdglass_1.0.41_all.ipk`. Bajty, verzia aj vnútorná identita sú zachované. Správca pluginov: **Balíčky vzhľadu → fullhdglass-warder-evolution**. [Overenie všetkých troch kategórií](docs/PLUGIN-PACKAGE-GROUPS.json).

## FullHDGlass 1.0.66 — 34,5°W a 50°E

Podpora 34,5°W a 50°E vo všetkých troch rozmeroch a pozadiach Transparent, White a Black. Kontrola kompletných pozadí satelitov aj providerov; uložené profily zostávajú zachované. Po aktualizácii reštartujte GUI.

Historické vydanie 1.0.66 už nie je súčasťou aktívnej retencie; [stiahnite podpísaný IPK z najnovšieho stabilného vydania](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/releases/latest). Pôvodné overenie všetkých troch pozadí a kontrolných súčtov zostáva historickým záznamom.

## FullHDGlass 1.0.67 — oprava poradia a ikon

Pozície 34,5°W a 50°E sú vo výberoch zoradené podľa orbitálnej pozície. Uložené výbery, pôvodné indexy a všetky tri pozadia zostávajú zachované. Po aktualizácii reštartujte GUI.

Historické vydanie 1.0.67 už nie je súčasťou aktívnej retencie; [stiahnite podpísaný IPK z najnovšieho stabilného vydania](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/releases/latest). Pôvodné overenie pozadí a kontrolných súčtov zostáva historickým záznamom.

## FullHDGlass 1.0.68 — picony v zozname staníc

Obnovené samostatné picony 50×30 v zozname staníc. Chýbajúce malé logo sa automaticky použije zo spoločného priečinka picon; veľké náhľady si zachovajú vlastnú sadu. Používa sa nastavená cesta skinu. Po aktualizácii reštartujte GUI.

## FullHDGlass 1.0.69 — picony v zozname staníc

Nová voľba Zdroj piconov v zozname staníc vo VÝBER KANÁLOV, hneď pod Typ. Predvolené Systémové nastavenie obnovuje pôvodné vyhľadávanie spred 1.0.68. Preferovať 50×30 je voliteľné a zachováva náhradu z picon. Po aktualizácii reštartujte GUI.
