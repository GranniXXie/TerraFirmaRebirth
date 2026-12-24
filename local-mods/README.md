# Extra mod jars (not in the CurseForge manifest)

These jars ship inside the CurseForge release package (`overrides/mods/`)
but are **not** resolvable from `manifest.json`, so a dev instance needs them
dropped into `mods/` manually.

## 1.1 branch: required on both sides (not an overrides jar)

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
- **Requires `tfcr-fixes` 1.7.17+ on both sides.** Also fixes an independent pre-existing crash: AllTheLeaks 1.1.12
  `UntrackedIssue001` vs JEI 19.76.1.484 `AbstractMethodError` on `LevelEvent.Unload` (dimension switch / respawn).
  `tfcr-fixes` 1.7.17 source is on `tfcr-fixes` `main` (`9dd354f`); local verified jar SHA-256 is
  `ce55474e705211121c9481b290214fde8311a905772df8c6a744050ac50257ca` (54,157 bytes) — upload/publish it via the normal release flow.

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
| `Opticores-*.jar` | Bundled in the CF release package; ask on Discord |
| `sable_fix_mod-*.jar` | Bundled in the CF release package; ask on Discord |
| `sableexplosionfix-*.jar` | Bundled in the CF release package; ask on Discord |

The easiest all-in-one source is the latest release zip from our CurseForge
page — just copy its `overrides/mods/` folder.

> Do not commit jars to this repository.
