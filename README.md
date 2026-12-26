# TerraFirma Rebirth 2 (TFCR2)

A hardcore, progression-driven **TerraFirmaCraft** total-conversion modpack for
**Minecraft 1.21.1 · NeoForge**, extended all the way from the stone age to
**aeronautics and a crewed Moon landing**.

> Development snapshot for **1.1.0** on Minecraft **1.21.1** with
> **NeoForge 21.1.268** and Java 21. This branch is undergoing migration
> tests. Back up worlds, players, teams and configuration before testing.
> Removed vehicles do not migrate automatically.

[Read the quest book](https://tfcr2-fieldbook.happylavender512.chatgpt.site/) · [图文任务书与反馈](docs/codex/2026-12-27/fieldbook.md)

Open any quest to copy a direct link or report an issue on that page. The
reader follows the 1.1.0 development build. In-game progress stays in the save.

See [the testing index and player guide](docs/codex/2026-12-26/README.md)
for changes, known limitations, and the release checklist.

This repository tracks the pack development files.

| Path | What it is |
|---|---|
| `kubejs/` | All KubeJS scripts: recipe overhauls, TFC/Create/Aeronautics integration, worldgen tweaks, item/block additions, JEI integration |
| `kubejs/assets` + `kubejs/data` | Quest-book translations (zh_cn / en_us / ru_ru / es_es), custom textures, datapack content |
| `config/` | Mod configuration tuned for the pack (FTB Quests book lives in `config/ftbquests/quests/`) |
| `global_packs/` | Required resource/data packs shipped with the instance |
| `manifest.json` / `modlist.html` | CurseForge subset and full development inventory |

> ⚠️ **No mod jars are stored in this repo.** See
> [Setting up a dev instance](#setting-up-a-dev-instance).

## Setting up a dev instance

Use the current branch and an authorized set of local files. The
manifest covers only the CurseForge subset. Match file versions and hashes
against [the source register](docs/codex/2026-12-26/sources.json) and
[the additional build notes](local-mods/README.md). Keep your existing
installation intact. Prepare new, empty destinations with Python 3.11+
from the repository root.

```sh
python tools/clean_candidate.py /path/to/input
python tools/clean_candidate.py /path/to/input --out /new/client
python tools/clean_candidate.py /path/to/input --out /new/server --server
python tools/check_candidate.py /new/client
python tools/check_candidate.py /new/server --server
```

Input directories contain `mods/` and, for the client, `shaderpacks/`.
The tool copies the listed files and checks their hashes. Supply a loader
installation separately. Keep personal options, operator lists, secrets,
logs and worlds outside release files. Check the KubeJS and game logs
after launch and test on a separate copy of the world.

## Contributing

We welcome contributions — recipes, quest text (any language), translations,
balance feedback, and bug reports. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) first.

- **Bug reports / suggestions:** open a GitHub Issue, or find us on Discord.
- **Pull requests:** please test in a dev instance before submitting.
  KubeJS startup errors are not acceptable in a PR.

## Custom mods developed for this pack

| Mod | Repository |
|---|---|
| TFCR Fixes, Field Notes and Expeditions | https://github.com/GranniXXie/tfcr-fixes |
| woodencog TFCR fork (TFC × Create compat) | https://github.com/GranniXXie/woodencog-TFCR |
| electroenergetics TFCR build | https://github.com/GranniXXie/electroenergetics-TFCR |
| TFCBetterBlastFurnace TFCR build | https://github.com/GranniXXie/tfcbetterbf-TFCR |
| kaleidoscopetfctavern TFCR port | https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR |
| Firmalife TFCR build | https://github.com/GranniXXie/firmalife-TFCR |
| tfc-ability-fix | https://github.com/GranniXXie/tfc-ability-fix |
| cosmo-return-clamp | https://github.com/GranniXXie/cosmo-return-clamp |

See [the tested source revision](https://github.com/GranniXXie/tfcr-fixes/tree/f4cc1dd3c3253e63265f83c0e34943b0eab49d2e) for the three TFCR projects. Some builds require local dependencies.

## License

All original scripts, configs, quest text and assets **in this repository**
are the work of the TFCR team and contributors. Individual mods keep their
own licenses — check their respective pages.
