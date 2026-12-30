# Picon catalogue updates after 1.0.14

> **Current:** FullHDGlass 1.0.165 (signed runtime generation 13) uses the current signed [picon data catalogue](https://github.com/Evolution-by-Warder/Picons-Warder-Evolution-Data). DAB installation can select positions; one complete ZIP for the selected classic 220 × 132 style is downloaded and only selected positions are installed. All in One and separate selections remain available. No new IPK is required; signed base 1.0.154 remains unchanged.

> **Recovery status, 2026-10-23:** Current release/publication and backup state are in [PROJECT-CONTINUITY.md](../PROJECT-CONTINUITY.md) and [BACKUP-RESTORE.md](BACKUP-RESTORE.md). Older version numbers, publication states and immediate-next-work instructions below are dated history. This banner does not retire graphics/compatibility rules or claim unresolved receiver findings are fixed.


Native channel-picon downloads for 50x30, 220x132 and 400x240 use one live
catalogue, including separate Canal+ SK and Canal+ CZ providers and full satellite
position packages:

`https://raw.githubusercontent.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/main/assets/warder/downloads/picons/channels/manifest.json`

Each download operation fetches and validates the current catalogue. The operation
then uses that snapshot until it completes, so a concurrent publication cannot
mix part hashes from two catalogue versions. A later operation reads the updated
catalogue, including in the same open download screen and without a GUI restart.

Picon-only publication must update the content-addressed archives, their manifest
records and SHA256SUMS together on an approval/work branch, verify them, and then
fast-forward main. Publish archives before or atomically with their catalogue.
Retain older content-addressed archives for in-flight downloads and older skins.
Do not overwrite the bytes behind an existing hash-based archive filename.

For this data-only publication, do not change the installed skin version,
warderPiconSync.py, update.json, update-test.json or any IPK. The optional TEST
catalogue and historical one-off release workflows do not control stable runtime.

The receiver accepts only the explicit official main catalogue and package root.
It validates the schema, package selection, sizes, paths, redirects, every part's
SHA-256 and the complete archive's SHA-256 before installing PNGs. There is no
fallback to an unvalidated or previously cached catalogue on an error.

## WARDER SIMPLE · oddelenie dát od softvéru

Existujúce kontroly FullHDGlass klasifikujú presný Git rozdiel medzi základom
PR a jeho HEAD pomocou spoločného overovača v `.github/warder/picon-ci.py`.
SAT, DTT, DAB a provideri patria do dátovej vetvy, skin a Radio majú vlastné
kontroly. Zmiešaný PR aktivuje zjednotenie zasiahnutých kontrol. Spoločný runtime
alebo inštalátor aktivuje obidve softvérové vetvy. CI smerovanie sa overuje
v existujúcej kontrole Git objektov. Zmeny workflow naďalej vyžadujú riadnu
kontrolu a explicitné zlúčenie, nie automatické vydanie.

Pre nové dáta pokračujú existujúce publikačné postupy. Katalóg Release sa
nezávisle reprodukuje dôveryhodným exportérom a overí proti nemenným prílohám.
Pri kompatibilnom RAW doplnení do existujúceho selektora sú povolené iba
nové časti presne pomenované v manifeste, v existujúcom chránenom umiestnení
a zoradené od `.part00`. Overuje sa SHA-256 častí, celého ZIPu, index,
CRC, nerozbitná matica variantov, rovnaké nové referencie v celej matici
a zachovanie všetkých existujúcich PNG po bajtoch. Pôvodné archívy ostávajú
dostupné. RAW cestou sa nesmie nahrádzať existujúce chránené artworky.
Pravidlá sa odvodzujú z predošlého overeného katalógu na `main`, bez
nového hashu alebo výnimky v CI pri každej dávke. Povinné dátové kontroly,
autorizácia rozsahu a ochrana `main` zostávajú v platnosti.

Dátový PR nezostavuje ani nevydáva IPK a nečaká na výsledok nesúvisiaceho
softvérového testu. Platnosť vydania potvrdí až nezávislé čítanie skutočných
produkčných dát a ich kontrolných súčtov, nie existencia vetvy alebo ZIPov
v pracovnom adresári.

### Posledných šesť BLACK piconov

Pri vydaní RAW katalógu sa `recent_black` odvodzuje zo zmenených
produkčných BLACK PNG 220×132. Rozsahy odkazujú na pôvodné bajty členov ZIPu.
Nové referencie sú na začiatku, predchádzajúce zvyšné pozície sa doplnia
v pôvodnom poradí. Dve rôzne servisné referencie môžu zdieľať rovnakú grafiku.
Zmena iného rozmeru, pozadia alebo prekrytého RAW balíka panel neprepisuje.
Existujúci Release exportér naďalej projektuje panel pre svoje dátové vydania.

Existujúci DTT builder generuje index spolu s katalógom a SHA256SUMS.
Pre ďalšie dávky s hotovými RAW ZIPmi sa v príprave použije rovnaký
projektor, bez opätovnej výroby PNG alebo ZIPov:

```sh
python3 .github/warder/picon-ci.py project-recent \
  --base "$BASE" --head "$STAGED_COMMIT" \
  --output assets/warder/downloads/picons/channels
```

`BASE` je predchádzajúci chránený main a `STAGED_COMMIT` pracovný commit
s hotovou RAW dávkou a jej kontrolným indexom. Projektor doplní oba dátové
súbory pred odoslaním do PR. Dátové CI odvodí očakávaný index nezávisle
a neprepustí chýbajúcu, ručne preusporiadanú ani neoverenú projekciu.
Samotná oprava vynechaného indexu je možná iba z najnovšej RAW aktivácie
na chránenej histórii, ktorú ešte nenahradil novší index ani Release.

Users need 1.0.14 for live downloads in all three supplied resolutions. Version
1.0.13 already supports the live catalogue for 220x132. Later approved
channel-picon changes need only another download from the skin; choose replacement
mode to overwrite existing PNGs. This does not enable automatic background file
installation. The separate 150x90 legacy option and pinned auxiliary assets retain their
existing migration policies.

Verification:

- `tools/test-live-picon-catalog.py` changes a served catalogue twice for each
  style in one receiver instance, with no code/version change, and checks that
  corrupt downloads cannot overwrite installed PNGs.
- `tools/test-picon-native-sync.py` uses the actual receiver manifest loader,
  archive downloader and selective installer against the public approved backend.
- `tools/test-complete-canalplus-install.py` checks both complete production
  packages in all three styles with the receiver queue and installer.

## Original satellite archive integration

The supplied source set covers 46 numeric satellite positions. Each supplied
50x30, 220x132 and 400x240 transparent, white and black archive is integrated
through an explicit position/selector binding. The supplied collection has no
transparent 400x240 archive for 68.5E. The existing 45W 220x132 packages remain
available. Menu positions 12.5W, 11.0W, 3.1E, 74.9E, 85.0E and 85.1E have no
matching supplied archive; never substitute a neighboring orbital position.

Import policy is append-only: an existing PNG filename always keeps its current
bytes. At 16.0E and 23.5E the release report records aggregate hashes of every
pre-existing PNG before and after integration. No approved picon, MASTER
background, skin layout or radio graphic is regenerated.

Provider membership continues to follow each existing 220x132 provider package.
New provider sizes use matching original artwork; a missing reference reuses the
approved provider PNG resized proportionally. Canal+ SK and CZ lists remain
separate. A generic position selection downloads the full matching position set,
not one provider's subset.

- Integration evidence: `reports/original-sets-integration-20261022.json`.
- Real receiver queue tests for two simultaneous positions and all nine size/style
  choices: `tools/test-original-set-routing.py`.
- Original integration tool: `tools/integrate-original-sets.py` (one-time migration;
  subsequent data-only updates do not run its version-changing runtime patch).

## Dávka XPicons z 7. 12. 2026

Spracované spoločne tri dodané ZIPy. Kontrolný základ FullHDGlass
[`c1229a8`](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/commit/c1229a86b4b43a70c104379bb6bcf44ab4a16ff1).
Aktívne referencie a typy boli porovnané s úplným súborom `lamedb` Vhannibal Motor
z 7. 12. 2026 a príslušnými TV a DVB-S rádio bouquetmi. Dátové dôkazy
[zdroj Vhannibal](https://www.vhannibal.net/) a [nové vysielania 13°E](https://en.kingofsat.net/new-13E).
Pri TV RACHUNEK je potvrdená [satelitná servisná stopa bez videa](https://en.kingofsat.net/freqs.php?aff=list&cl=pol&filtre=Clear&lim=60&ordre=sid&pos=13E&standard=Digital).
Internetové rádiá nie sú súčasťou dávky.

Z 241 unikátnych referencií je 141 už v celej deväťvariantovej matici, bez jediného prepísaného piconu. Kandidát aktualizuje 9 balíkov Astra 19,2°E a 9 balíkov Hot Bird 13°E. Doplnených je 63 TV a 24 DVB-S rádiových referencií, spolu 783 PNG. Pri 86 referenciách sú použité všetky existujúce Warder donory bez zmeny bajtov. Iberalia TV prešla zmrazeným MASTER V9 a kontrolou WHOLE_COLOURED_LOGO_V2. Dvanásť záznamov zostalo REVIEW a TV RACHUNEK je technická služba mimo publikovania. Jednotlivé položky a dôvody sú zaznamenané nižšie.

Existujúci dátový postup WARDER SIMPLE RAW s `recent_black` v tom istom manifeste. Všetkých 74 972 pôvodných PNG a predchádzajúce RAW cesty zostali zachované. Bez IPK, zmeny kódu či zásahu do samostatného internetového rádia.

<details>
<summary>Referencie a pôvod schválených grafík</summary>

| Referencia | Služba | Výsledok | Warder donor alebo dôvod |
| --- | --- | --- | --- |
| `1_0_19_1DB3_434_1_C00000_0_0_0` | L'EQUIPE | READY | `1_0_1_529_2E7C_13F_820000_0_0_0.png` |
| `1_0_19_1DB4_434_1_C00000_0_0_0` | BFM TV | READY | `1_0_1_587_170C_13F_820000_0_0_0.png` |
| `1_0_19_1DB6_434_1_C00000_0_0_0` | RMC STORY | READY | `1_0_19_2075_432_1_C00000_0_0_0.png` |
| `1_0_19_1DB7_434_1_C00000_0_0_0` | CANAL+LIVE 5 | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_1DB8_434_1_C00000_0_0_0` | CANAL+LIVE 6 | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_1DBB_434_1_C00000_0_0_0` | CANAL+LIVE 7 | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_20D7_43C_1_C00000_0_0_0` | NOVELAS+ | READY | `1_0_1_3AD6_514_13E_820000_0_0_0.png` |
| `1_0_19_20D8_43C_1_C00000_0_0_0` | DORCEL XXX | READY | `1_0_19_24CE_43C_1_C00000_0_0_0.png` |
| `1_0_19_20D9_43C_1_C00000_0_0_0` | RFM TV | READY | `1_0_19_24D3_43C_1_C00000_0_0_0.png` |
| `1_0_19_20DA_43C_1_C00000_0_0_0` | TV BREIZH | READY | `1_0_19_24D4_43C_1_C00000_0_0_0.png` |
| `1_0_19_20DB_43C_1_C00000_0_0_0` | PLANETE+AVENTURE | READY | `1_0_16_24D5_43C_1_C00000_0_0_0.png` |
| `1_0_19_20DC_43C_1_C00000_0_0_0` | PIWI+ | READY | `1_0_19_24D2_43C_1_C00000_0_0_0.png` |
| `1_0_19_20DD_43C_1_C00000_0_0_0` | PLANETE+CRIME | READY | `1_0_19_24C1_43C_1_C00000_0_0_0.png` |
| `1_0_19_20DF_43C_1_C00000_0_0_0` | MELODY | READY | `1_0_19_24CC_43C_1_C00000_0_0_0.png` |
| `1_0_19_20E2_43C_1_C00000_0_0_0` | NICKELODEON | READY | `1_0_19_24CD_43C_1_C00000_0_0_0.png` |
| `1_0_19_20E3_43C_1_C00000_0_0_0` | CANAL+LIVE 4 | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_2329_442_1_C00000_0_0_0` | CANAL+GRAND ECRAN | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_2345_2328_13E_820000_0_0_0` | Rudaw HD | READY | `1_0_19_1FA_384_13E_820000_0_0_0.png` |
| `1_0_19_24B9_446_1_C00000_0_0_0` | ANIMAUX | READY | `1_0_1_5AE_170C_13F_820000_0_0_0.png` |
| `1_0_19_24BA_446_1_C00000_0_0_0` | ACTION | READY | `1_0_19_4286_446_1_C00000_0_0_0.png` |
| `1_0_19_24BB_446_1_C00000_0_0_0` | RTL9 | READY | `1_0_1_5AB_170C_13F_820000_0_0_0.png` |
| `1_0_19_24BC_446_1_C00000_0_0_0` | AB1 | READY | `1_0_19_5AC_170C_13F_820000_0_0_0.png` |
| `1_0_19_24BF_446_1_C00000_0_0_0` | CHASSE ET PECHE | READY | `1_0_1_5AF_170C_13F_820000_0_0_0.png` |
| `1_0_19_24C0_446_1_C00000_0_0_0` | SEASONS | READY | `1_0_16_4285_446_1_C00000_0_0_0.png` |
| `1_0_19_24C2_446_1_C00000_0_0_0` | CANAL J | READY | `1_0_19_428E_446_1_C00000_0_0_0.png` |
| `1_0_19_24C3_446_1_C00000_0_0_0` | BEIN SPORTS MAX 7 | READY | `1_0_19_2585_448_1_C00000_0_0_0.png` |
| `1_0_19_24C4_446_1_C00000_0_0_0` | BEIN SPORTS MAX 8 | READY | `1_0_19_2586_448_1_C00000_0_0_0.png` |
| `1_0_19_24C5_446_1_C00000_0_0_0` | BEIN SPORTS MAX 9 | READY | `1_0_19_2587_448_1_C00000_0_0_0.png` |
| `1_0_19_24C7_446_1_C00000_0_0_0` | TEVA | READY | `1_0_19_271A_44C_1_C00000_0_0_0.png` |
| `1_0_19_24CA_446_1_C00000_0_0_0` | UNIONTV | REVIEW | Provider listing confirms UNIONTV but supplied logo identity is not independently resolved. |
| `1_0_19_24D0_446_1_C00000_0_0_0` | AUTOMOTO LA CHAINE | READY | `1_0_19_427C_446_1_C00000_0_0_0.png` |
| `1_0_19_24D1_446_1_C00000_0_0_0` | TOUTE L'HISTOIRE | READY | `1_0_19_5B3_170C_13F_820000_0_0_0.png` |
| `1_0_19_24D2_446_1_C00000_0_0_0` | BEIN SPORTS MAX 10 | READY | `1_0_19_2588_448_1_C00000_0_0_0.png` |
| `1_0_19_24D3_446_1_C00000_0_0_0` | CHAINE EVENEMENT | REVIEW | Generic event slot, stable station identity and permanent graphic not established. |
| `1_0_19_24D4_446_1_C00000_0_0_0` | DORCEL TV | READY | `1_0_19_24CF_43C_1_C00000_0_0_0.png` |
| `1_0_19_2649_44A_1_C00000_0_0_0` | PINK X | REVIEW | Pink X active, but the pink X mark is not supported by an approved exact-current graphic. |
| `1_0_19_7853_3F8_1_C00000_0_0_0` | M+ GOLF HD. | READY | `1_0_1_7789_424_1_C00000_0_0_0.png` |
| `1_0_19_7854_3F8_1_C00000_0_0_0` | CAZAyPESCA HD. | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_19_7855_3F8_1_C00000_0_0_0` | M+DEPORTESHD. | READY | `1_0_1_778F_424_1_C00000_0_0_0.png` |
| `1_0_19_7856_3F8_1_C00000_0_0_0` | M+LCAMPEONES. | READY | `1_0_19_78B4_3EC_1_C00000_0_0_0.png` |
| `1_0_19_7857_3F8_1_C00000_0_0_0` | M+ VAMOS 3 HD. | READY | `1_0_19_78B5_3EC_1_C00000_0_0_0.png` |
| `1_0_19_7859_3F8_1_C00000_0_0_0` | M+ HITS HD. | READY | `1_0_1_76CA_40E_1_C00000_0_0_0.png` |
| `1_0_19_785E_3F8_1_C00000_0_0_0` | M+ CLÁSICOS HD. | READY | `1_0_1_77C6_40A_1_C00000_0_0_0.png` |
| `1_0_19_785F_3F8_1_C00000_0_0_0` | M+Documentales HD. | READY | `1_0_1_7471_3F0_1_C00000_0_0_0.png` |
| `1_0_19_EF88_3F9_1_C00000_0_0_0` | SAT.1 HD Austria | READY | `1_0_19_14B4_407_1_C00000_0_0_0.png` |
| `1_0_19_EF89_3F9_1_C00000_0_0_0` | ProSieben HD Austria | READY | `1_0_19_14B5_407_1_C00000_0_0_0.png` |
| `1_0_1F_109F_3EE_1_C00000_0_0_0` | La Septima | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_1F_378C_44C_13E_820000_0_0_0` | La Trois | REVIEW | WHOLE_COLOURED_LOGO_CHANGED |
| `1_0_1_1132_2AF8_13E_820000_0_0_0` | CANAL+ 1 HD | READY | `1_0_1_3D87_2C88_13E_820000_0_0_0.png` |
| `1_0_1_118A_2AF8_13E_820000_0_0_0` | TV RACHUNEK | TECHNICAL | TV RACHUNEK, provider/billing service with audio but no video, not a regular TV or radio station (SID 4490 at 10719 V). |
| `1_0_1_1C21_430_1_C00000_0_0_0` | F3 ALPES | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_20D1_43C_1_C00000_0_0_0` | F3 NORD | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_20D2_43C_1_C00000_0_0_0` | F3 CENTRE | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_20D3_43C_1_C00000_0_0_0` | F3 AQUITAINE | READY | `1_0_1_207B_432_1_C00000_0_0_0.png` |
| `1_0_1_20D4_43C_1_C00000_0_0_0` | F3 LIMOUSIN | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_24CC_446_1_C00000_0_0_0` | F3 NORMANDIE H | READY | `1_0_1_232F_442_1_C00000_0_0_0.png` |
| `1_0_1_24CE_446_1_C00000_0_0_0` | F3 CHAMP ARDENNE | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_24CF_446_1_C00000_0_0_0` | F3 LORRAINE | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_271F_44C_1_C00000_0_0_0` | F3 POITOU CHARENT | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_2721_44C_1_C00000_0_0_0` | F3 PARIS IDF | READY | `1_0_19_245D_440_1_C00000_0_0_0.png` |
| `1_0_1_2722_44C_1_C00000_0_0_0` | F3 PAYS DE LA LOIRE | READY | `1_0_19_2333_442_1_C00000_0_0_0.png` |
| `1_0_1_75F9_3F6_1_C00000_0_0_0` | NOVA. | READY | `1_0_1_7469_3F0_1_C00000_0_0_0.png` |
| `1_0_1_75FA_3F6_1_C00000_0_0_0` | M+ VAMOS 3. | READY | `1_0_19_78B5_3EC_1_C00000_0_0_0.png` |
| `1_0_1_75FE_3F6_1_C00000_0_0_0` | M+ Originales. | READY | `1_0_1_7478_3F0_1_C00000_0_0_0.png` |
| `1_0_1_75FF_3F6_1_C00000_0_0_0` | AXN. | READY | `1_0_1_7477_3F0_1_C00000_0_0_0.png` |
| `1_0_1_7600_3F6_1_C00000_0_0_0` | ARAGON TV INT. | READY | `1_0_1_7473_3F0_1_C00000_0_0_0.png` |
| `1_0_1_7601_3F6_1_C00000_0_0_0` | LA 2. | READY | `1_0_1_7474_3F0_1_C00000_0_0_0.png` |
| `1_0_1_7602_3F6_1_C00000_0_0_0` | STAR Channel. | READY | `1_0_19_746F_3F0_1_C00000_0_0_0.png` |
| `1_0_1_7604_3F6_1_C00000_0_0_0` | M+ DRAMA. | READY | `1_0_19_750B_420_1_C00000_0_0_0.png` |
| `1_0_1_7606_3F6_1_C00000_0_0_0` | Disney Channel. | READY | `1_0_1_1CC5_1CE8_71_820000_0_0_0.png` |
| `1_0_1_7607_3F6_1_C00000_0_0_0` | M+ ACCIÓN. | READY | `1_0_19_7509_420_1_C00000_0_0_0.png` |
| `1_0_1_7608_3F6_1_C00000_0_0_0` | NAT GEO WILD. | READY | `1_0_19_77_4_85_C00000_0_0_0.png` |
| `1_0_1_760A_3F6_1_C00000_0_0_0` | IBERALIA TV. | READY | MASTER V9 a WHOLE_COLOURED_LOGO_V2 |
| `1_0_1_760B_3F6_1_C00000_0_0_0` | M+ COMEDIA. | READY | `1_0_1_746D_3F0_1_C00000_0_0_0.png` |
| `1_0_1_760E_3F6_1_C00000_0_0_0` | M+ Documentales. | READY | `1_0_1_7471_3F0_1_C00000_0_0_0.png` |
| `1_0_1_7A7A_410_1_C00000_0_0_0` | EURONEWS GERMAN SD | REVIEW | Frozen MASTER contrast QC requires review. |
| `1_0_2_1C3E_430_1_C00000_0_0_0` | RFM | READY | `1_0_2_23DF_446_1_C00000_0_0_0.png` |
| `1_0_2_1C3F_430_1_C00000_0_0_0` | CHERIE FM | READY | `1_0_2_23E1_446_1_C00000_0_0_0.png` |
| `1_0_2_1C40_430_1_C00000_0_0_0` | RADIO NOTRE DAME | READY | `1_0_2_23EA_446_1_C00000_0_0_0.png` |
| `1_0_2_1DCE_434_1_C00000_0_0_0` | NOVA | READY | `1_0_2_23DA_446_1_C00000_0_0_0.png` |
| `1_0_2_1DCF_434_1_C00000_0_0_0` | RADIO FG | READY | `1_0_2_23DB_446_1_C00000_0_0_0.png` |
| `1_0_2_1DD0_434_1_C00000_0_0_0` | CONTACT FM | READY | `1_0_2_23DC_446_1_C00000_0_0_0.png` |
| `1_0_2_1F5E_438_1_C00000_0_0_0` | EUROPE 2 | READY | `1_0_2_23E0_446_1_C00000_0_0_0.png` |
| `1_0_2_1F5F_438_1_C00000_0_0_0` | SKYROCK | READY | `1_0_2_23E3_446_1_C00000_0_0_0.png` |
| `1_0_2_20EE_43C_1_C00000_0_0_0` | NOSTALGIE | READY | `1_0_2_1012_451_35_C00000_0_0_0.png` |
| `1_0_2_20EF_43C_1_C00000_0_0_0` | JAZZ RADIO | READY | `1_0_2_23D9_446_1_C00000_0_0_0.png` |
| `1_0_2_20F0_43C_1_C00000_0_0_0` | NRJ | READY | `1_0_2_23DE_446_1_C00000_0_0_0.png` |
| `1_0_2_227E_440_1_C00000_0_0_0` | RIRE & CHANSONS | READY | `1_0_2_23D0_446_1_C00000_0_0_0.png` |
| `1_0_2_227F_440_1_C00000_0_0_0` | SUD RADIO | READY | `1_0_2_2395_446_1_C00000_0_0_0.png` |
| `1_0_2_2280_440_1_C00000_0_0_0` | TSF JAZZ | READY | `1_0_2_23D7_446_1_C00000_0_0_0.png` |
| `1_0_2_2346_442_1_C00000_0_0_0` | ICI | READY | `1_0_2_23C7_446_1_C00000_0_0_0.png` |
| `1_0_2_2347_442_1_C00000_0_0_0` | RFI INTERNAT | READY | `1_0_2_23CB_446_1_C00000_0_0_0.png` |
| `1_0_2_2348_442_1_C00000_0_0_0` | EUROPE 1 | READY | `1_0_2_23CE_446_1_C00000_0_0_0.png` |
| `1_0_2_259E_448_1_C00000_0_0_0` | FIP | READY | `1_0_2_23C3_446_1_C00000_0_0_0.png` |
| `1_0_2_259F_448_1_C00000_0_0_0` | FRANCE INFO | READY | `1_0_2_23C4_446_1_C00000_0_0_0.png` |
| `1_0_2_25A0_448_1_C00000_0_0_0` | FRANCE INTER | READY | `1_0_2_23C5_446_1_C00000_0_0_0.png` |
| `1_0_2_2666_44A_1_C00000_0_0_0` | BEUR FM | READY | `1_0_2_23EE_446_1_C00000_0_0_0.png` |
| `1_0_2_2667_44A_1_C00000_0_0_0` | FRANCE CULTURE | READY | `1_0_2_23C6_446_1_C00000_0_0_0.png` |
| `1_0_2_2668_44A_1_C00000_0_0_0` | MELODY | READY | `1_0_2_23B8_446_1_C00000_0_0_0.png` |
| `1_0_2_7A79_410_1_C00000_0_0_0` | NAIZ irratia | READY | `1_0_2_18F6_3F4_1_C00000_0_0_0.png` |

</details>

SHA-256 podkladov

- `78481d1f474c8fd776e12bb3ff54fba22ee735c797b1a7f1169320375e87fa3f` — DVB-S_19.2E_XPicons_220x132_32 Bit_transparent_Sky Cornerlogo_2026(1).zip
- `60a67b1a89db4340a38f80278b47fb3c0fb35ed66a11a0ad39953530d169ff2e` — Update_XPicons_220x132_32 Bit_nornal (1)(1).zip
- `4f7f42c289a84c502be3f972026f51928282e220a87957eb860bd39540609477` — Update_XPicons_220x132_32 Bit_nornal(1).zip
- `c1b4d3e6d118f55e6a1c9a97e0bb68df1600df0ab5d99440746af2bcefdbf9e4` — Vhannibal Motor 7. 12. 2026

## Schválené náhľady z dávky XPicons

Vlastník prijal všetkých 12 ukážok MASTER V9. Vzhľad publikovaných variantov
220 × 132 zodpovedá schválenej snímke SHA-256 `63837b8600d26efab9cb57a301d55676f1ae6b8c71ce2cbe6f915281340b7a5e`.
Osem skorších kontrastných výhrad pri BLACK je vizuálne schválených bez
prefarbenia originálov. La Trois je tiež bez farebného zásahu. Iba pri
Chaîne Événement na WHITE sa podľa zadania stmavilo pôvodne svetlé písmo.
Farby značky, alfa, pozadie a BLACK zostali nezmenené.

Do druhej RAW dávky sa zaradilo 10 jednoznačných servisných referencií a 90 PNG
v 18 balíkoch. Predošlých 75 755 PNG a staršie RAW cesty zostali zachované.
Nejde o aktualizáciu grafík starších referencií ani o zmenu IPK či skinu.

| Referencia | Služba | Pozícia |
| --- | --- | --- |
| `1_0_19_20E3_43C_1_C00000_0_0_0` | CANAL+LIVE 4 | 192E |
| `1_0_19_1DB7_434_1_C00000_0_0_0` | CANAL+LIVE 5 | 192E |
| `1_0_19_1DB8_434_1_C00000_0_0_0` | CANAL+LIVE 6 | 192E |
| `1_0_19_1DBB_434_1_C00000_0_0_0` | CANAL+LIVE 7 | 192E |
| `1_0_19_2329_442_1_C00000_0_0_0` | CANAL+GRAND ECRAN | 192E |
| `1_0_19_7854_3F8_1_C00000_0_0_0` | CAZAyPESCA HD. | 192E |
| `1_0_1F_109F_3EE_1_C00000_0_0_0` | La Septima | 192E |
| `1_0_1_7A7A_410_1_C00000_0_0_0` | EURONEWS GERMAN SD | 192E |
| `1_0_1F_378C_44C_13E_820000_0_0_0` | La Trois | 130E |
| `1_0_19_24D3_446_1_C00000_0_0_0` | CHAINE EVENEMENT | 192E |

Chaîne Événement je [tá istá televízna služba s novým SID 9427](https://es.kingofsat.info/channelhistory.php?ch=24869).
La Trois je [aktívna pod SID 14220](https://en.kingofsat.net/freqs.php?aff=zap&cl=fra&filtre=no&lim=40&ordre=freq&pos=13E&standard=All).

UNIONTV a Pink X ostávajú bez zápisu do produkcie. Dodaná grafika UNIONTV
nesúhlasí s [logom operátora CANAL+](https://boutique.canalplus.com/articles/canal-indiv/les-packs-de-chaines-adulte)
ani s doterajšou grafikou Warder pod SID 9614. Dodaná grafika Pink X
nesúhlasí s grafikou Warder pod SID 10011. [Nový aj starý SID Pink X sú overené](https://en.kingofsat.tv/detail-pinkx-hd).
Schválené ukážky nie sú automaticky nahradené odlišnými donormi.
