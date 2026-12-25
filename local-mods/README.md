# Additional dependencies · 1.1.0 development branch

Use the [current inventory](../docs/codex/2026-12-26/sources.json) for
every file. The `shared` flag selects the common subset for the dedicated
server. The manifest covers only CurseForge. Keep any renamed downloads
under the exact target name in the inventory and verify SHA-256. A matching
file does not grant permission to redistribute it.

Build these three projects from the [same revision](https://github.com/GranniXXie/tfcr-fixes/tree/f4cc1dd3c3253e63265f83c0e34943b0eab49d2e) and install them on both sides.

- TFCR Fixes 1.8.13 in the root project
- TFCR Field Notes 1.0.0 in `field-notes`
- TFCR Expeditions 1.0.0 in `expeditions`

Follow the build notes in that revision. Verify independently rebuilt jars
before changing the recorded hashes. Use the pack scripts, quests and configs
from the same pack commit. Remove the previous TFCR Fixes jar. This branch
also removes World Border and Collective. Test removed content on a backup.

- Install [Firma Civilization Unofficial Port 1.0.4](https://www.curseforge.com/minecraft/mc-mods/firma-civilization-unofficial-port/files/10458119) from project 1860146, file 10458119. SHA-256 `e0ee57c3e2c1b40647d27ccef1fb971806850d2cd320b0c24de541f469556ab1`. AlekiShips is embedded. The CurseForge entry is in the manifest.
- Apply the matching KubeJS assets, data and scripts, FirmaCiv server config and FTB quest files. Keep an independent save backup before adding registry content. See the [test notes](../docs/codex/2026-12-25/arrival-and-progression.md).

## Earlier records

The following sections document earlier builds and sourcing history. Use the
current inventory above to select files. In particular, historical links to
different versions do not replace the tested artifacts.

## Earlier 1.1 compatibility notes

Use the build in the candidate section above. Earlier build numbers below identify the original tests and do not need to be installed alongside it.

The file list inherited from the 1.0 manifest is **not** a 1.1 lockfile. Use the 1.1 snapshot plus
[Create Animal Harness 0.2.0](https://www.curseforge.com/minecraft/mc-mods/create-animal-harness/files/10049641)
(`aeronautics_harness`, `create-animal-harness-0.2.0.jar`, SHA-256
`f121f77ed0ad98703043100e3d76fbb724c824d068f195a4288dc48846325aec`).
Use this required entry in the 1.1 CurseForge manifest: `{"projectID": 1837400, "fileID": 10049641, "required": true}`.
All Rights Reserved: do not put the JAR in overrides or mirror the binary. See the [migration and verification checklist](../docs/astra/2026-12-24-static-snow/RESULT-PACK-MODS-HARNESS.md).

## 1.1.0release: Firmalife Beehive Greenhouse 1.3.6 (required, both sides)

- `fl_beehive_greenhouse` · `fl_beehive_greenhouse-1.21.1-1.3.6.jar` · 9789 bytes.
  SHA-256: `56509a187ec2967048cb06611f1b78877592c92ded92a21526cf8c90d9179568`.
- Player-provided MIT build: ship in `overrides/mods/` (install into `mods/`
  on client **and** server), not in `manifest.json` or Git. Redistribution is
  permitted with the original copyright and MIT permission notice. The supplied
  archive has no separate license file: obtain and include the original notice
  alongside the binary before distribution. Do not infer a copyright holder
  from the placeholder author `you` or send reports to `example.invalid`.
- With Firmalife 3.0.16 and HardCore, wooden and wild beehives in valid
  greenhouses use the effective indoor temperature, **not** a second climate
  station tier bonus. Flowers and normal colony requirements still apply.
  For stale hoe/Jade readings, stand within 12 blocks and try `/flbg refresh`
  (Chinese replies in all locales). The archive has no `pack.mcmeta`; check
  the receiver tag and actual hive temperatures on the target server.

## 1.1.0release: TFC NotRotten Memory Fix 1.0.0 (player-provided MIT, both sides)

- `tfcnotrottenfix` · `tfcnotrottenfix-1.0.0.jar` · 16,650 bytes · display name "TFC NotRotten Memory Fix".
  SHA-256: `84e734bf95623c83c21210b933ebdc7d21c9a673083c7af2023d046bf7891b7f`.
- Ship in `overrides/mods/` (install into `mods/` on client **and** server), not in `manifest.json` or Git.
- Keep the existing KubeJS F131 changes (`tfc:and` + `not_rotten_display.js`) alongside this jar: they complement
  each other (KubeJS avoids expanding `not_rotten` inside those recipes; the jar shares one global
  `getItems()`/`getStackingIds()` result for every `NotRottenIngredient` wrapper and clears selected static caches on level/world teardown).
- Isolated sandbox A/B evidence: `docs/astra/2026-12-24-static-snow/evidence/memory-jar-ab-20261224.json`
  (live ItemStack instances 5.06M -> 0.65M, GC-after heap ~388 MB lower, clean exit, zero mixin/script errors).
- **This test used `tfcr-fixes` 1.7.18 on both sides.** 1.7.17+ fixed an independent pre-existing crash: AllTheLeaks 1.1.12
  `UntrackedIssue001` vs JEI 19.76.1.484 `AbstractMethodError` on `LevelEvent.Unload` (dimension switch / respawn).
  **1.7.18 also fixes F028 cellar preservation tier inversion** (`tier 1/2/3` were mapped to `SHELVED_2`/`SHELVED_3`/`SHELVED` so ≤0°C regressed;
  now maps to `SHELVED`/`SHELVED_2`/`SHELVED_3` and `HUNG`/`HUNG_2`/`HUNG_3`, with stale-trait cleanup on transitions, item transfer and sealed vessels).
  `tfcr-fixes` 1.7.18 source is on `tfcr-fixes` `main` (merge `6d02db8`, report `RESULT-F028-1.7.18.md`); verified jar is 60,407 bytes, SHA-256
  `07497a40e2f18314a3995b7ccf8f8a20ae8e5c022d3fa34ed339a2c8da31647c`.
- Server note: `tfcr-fixes` 1.7.18 targets the pack's fixed HardCore build `firmalifehardcore-neoforge-0.3.4-beta-tfc4.2.16-fix.jar`
  (HardCore bytecode unchanged by the F028 fix; server and client must use the same HardCore fix jar and matching TFCR Fixes versions).

## Our own builds (GitHub Releases)

| Jar | Where to get it |
|---|---|
| `tfcr-fixes-*.jar` | https://github.com/GranniXXie/tfcr-fixes/releases |
| `woodencog-*-TFCR.jar` | https://github.com/GranniXXie/woodencog-TFCR/releases |
| `electroenergetics-*-TFCR.jar` | https://github.com/GranniXXie/electroenergetics-TFCR/releases |
| `TFCBetterBlastFurnace-TFCR-*.jar` | https://github.com/GranniXXie/tfcbetterbf-TFCR/releases |
| `kaleidoscopetfctavern-*.jar` | https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR/releases |
| `tfc-ability-fix-*.jar` | https://github.com/GranniXXie/tfc-ability-fix/releases |

## Third-party mods

| Jar | Where to get it |
|---|---|
| `tracks_plus-*.jar` | CurseForge: https://www.curseforge.com/minecraft/mc-mods/create-track |
| `voxy-*.jar` | Modrinth: https://modrinth.com/mod/voxy (bundled with the author's modpack permission) |
| `lod-server-support-*.jar` | Modrinth: https://modrinth.com/mod/lod-server-support |
| `Opticores-1.1.1+1.21.x.jar` | [OptiCore 1.1.1 on Modrinth](https://modrinth.com/mod/opticores/version/sdoLjZoP). Replace 1.0.9 in the client. The new metadata declares MIT while the embedded LICENSE_opticores still says CC0 1.0. Use the upstream download for this candidate. |
| `sable_fix_mod-*.jar` | Bundled in the CF release package; ask on Discord |
| `sableexplosionfix-*.jar` | Bundled in the CF release package; ask on Discord |

The easiest all-in-one source is the latest release zip from our CurseForge
page — just copy its `overrides/mods/` folder.

> Do not commit jars to this repository.
