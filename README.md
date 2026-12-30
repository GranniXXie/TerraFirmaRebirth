# TerraFirma Rebirth 2 (TFCR2)

A hardcore, progression-driven **TerraFirmaCraft** total-conversion modpack for
**Minecraft 1.21.1 · NeoForge**, extended all the way from the stone age to
**aeronautics and a crewed Moon landing**.

> Testing 1.1.0 with Minecraft 1.21.1, NeoForge 21.1.268, Java 21 and TFC 4.2.17.
> Start a new world. This build changes world generation and the dimension height.
> Keep previous saves in their original installation.

[Online quests and feedback](https://tfcr2-fieldbook.happylavender512.chatgpt.site/) · [Build notes and limitations](docs/codex/2026-12-30/README.md)

Choose the world mode during creation. To play with normal TFC seasons, turn story mode off. In a story world open the inventory calendar to see how many of the 360 days remain. Chapter 0 links to the controls. Only the singleplayer owner or a server operator can change the mode after creation. Switching off pauses the countdown and extra cooling. Switching back on resumes the same clock.

The website shows the quests in four languages. Players can copy page links and send feedback. Quest progress stays in the game.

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
against [the source register](docs/codex/2026-12-30/sources.json) and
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
after launch and test with a new world.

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
| TFCR Fixes, Field Notes and pack modules | [Pinned sources](https://github.com/GranniXXie/tfcr-fixes/tree/216eec942509bda6d2f9790e288d44e2302cb12e) |
| woodencog TFCR fork (TFC × Create compat) | https://github.com/GranniXXie/woodencog-TFCR |
| electroenergetics TFCR build | https://github.com/GranniXXie/electroenergetics-TFCR |
| TFCBetterBlastFurnace TFCR build | https://github.com/GranniXXie/tfcbetterbf-TFCR |
| kaleidoscopetfctavern TFCR port | https://github.com/GranniXXie/kaleidoscopetfctavern-TFCR |
| Firmalife TFCR build | https://github.com/GranniXXie/firmalife-TFCR |
| tfc-ability-fix | https://github.com/GranniXXie/tfc-ability-fix |
| cosmo-return-clamp | https://github.com/GranniXXie/cosmo-return-clamp |

Use the [same source revision](https://github.com/GranniXXie/tfcr-fixes/tree/216eec942509bda6d2f9790e288d44e2302cb12e) for the TFCR modules. Some builds require local dependencies.

## License

All original scripts, configs, quest text and assets **in this repository**
are the work of the TFCR team and contributors. Individual mods keep their
own licenses — check their respective pages.
