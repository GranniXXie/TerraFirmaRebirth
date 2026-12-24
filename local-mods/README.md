# Extra mod jars (not in the CurseForge manifest)

These jars ship inside the CurseForge release package (`overrides/mods/`)
but are **not** resolvable from `manifest.json`, so a dev instance needs them
dropped into `mods/` manually.

## 1.1 branch: required on both sides (not an overrides jar)

The checked-in 1.0 manifest is **not** a 1.1 lockfile. Use the 1.1 snapshot plus
[Create Animal Harness 0.2.0](https://www.curseforge.com/minecraft/mc-mods/create-animal-harness/files/10049641)
(`aeronautics_harness`, `create-animal-harness-0.2.0.jar`, SHA-256
`f121f77ed0ad98703043100e3d76fbb724c824d068f195a4288dc48846325aec`).
Use this required entry in the 1.1 CurseForge manifest: `{"projectID": 1837400, "fileID": 10049641, "required": true}`.
All Rights Reserved: do not put the JAR in overrides or mirror the binary. See the [migration and verification checklist](../docs/astra/2026-12-24-static-snow/RESULT-PACK-MODS-HARNESS.md).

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
