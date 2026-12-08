# FullHDGlass Warder Evolution – produkčné IPK

Od 8. decembra 2026 sa podľa schválenej retencie v `main/packages/` ponechávajú štyri ostré vydania: **1.0.128, 1.0.127, 1.0.126 a 1.0.121**. K nim sú uvedené príslušné oficiálne SHA-256 súbory. Staršie kópie sa odstránili len z aktuálneho stromu; Git história, tagy, GitHub Releases a ich prílohy sa nemenia.

- **Ostrý kanál:** `update-production.json` na `main`, aktuálne 1.0.128. Táto údržba jeho obsah ani URL nemení.
- **Migračná výnimka 1.0.18:** `main/update.json` a jeho IPK sa zachovávajú. Ide o prechod zo starej identity FullHDGlass17, nie o test.
- **Výnimka 1.0.72:** IPK aj SHA zostávajú v tejto dávke zachované.
- **Historické súkromné TEST kanály 1.0.93 a 1.0.94:** vyradené, bez ponuky balíka. Stabilný publikačný postup vyradený kanál znova nezapne.
- **Staršie archívne kópie:** 1.0.91–1.0.93 sú zachované pod [tagom v1.0.94](https://github.com/Evolution-by-Warder/FullHDGlass-Warder-Evolution/tree/v1.0.94/packages); 1.0.94, 1.0.96–1.0.102 a 1.0.114 zostávajú v GitHub Releases. Nevytvoril sa nový IPK.

Podrobnosti: [retenčná politika](../docs/RELEASE_RETENTION_POLICY.md) a [inventár Trezor #5](https://github.com/Evolution-by-Warder/Trezor/issues/5).
