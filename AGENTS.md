# AGENTS.md

## Active Astra task branch

The current task for this working branch is in [`docs/astra/2026-12-24-static-snow/TASK.md`](docs/astra/2026-12-24-static-snow/TASK.md). Read that file and `HANDOFF-KIMI-20261223.md` in the same directory before editing.

- Work only on branch `astra/static-snow-20261224`. Do not commit to or merge into `main`.
- Push commits to `origin/astra/static-snow-20261224`; never force-push.
- This branch contains a snapshot of the current TFCR2 1.1 `kubejs/` development layer plus selected configs and task evidence. `main` and `manifest.json` are intentionally not treated as the current modpack state.
- Do not commit mod JARs, saves, full logs, credentials, tokens or API keys. Do not print secrets.
- Player-feedback items are the top priority. Follow the batch order in `TASK.md` and `docs/astra/2026-12-24-static-snow/BATCHES.md`; do not substitute the older static/snow task unless that batch is explicitly requested.
- Keep feedback state in `docs/astra/2026-12-24-static-snow/ledger/feedback-ledger.json`. Never mark an item runtime-tested unless runtime evidence exists, and never publish internal-only exploit details.
- Keep fixes scoped to the active task/batch. Use KubeJS/config solutions; do not commit or directly patch mod JARs.
- Preserve vanilla/TFC recipe-removal intent. Check existing removal rules before re-adding anything.
- Run static validation before committing. Clearly distinguish static validation from runtime tests that require a local game instance.
- Do not call another AI API. Do not read or commit credential files.
