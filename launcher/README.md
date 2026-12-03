# Eternal Recurrence launcher catalog

`catalog.json` lists installable editions and optional packs. The launcher
reads it from the `main` branch. Keep visible labels in plain ASCII.

- Each edition has an ID, a version, a local dungeon filename, and its
  internal Grimrock save version.
- Each pack has its own version, language, flag, label and explicit list of
  compatible edition IDs. French voices require the French translation.
- Each download specifies its release URL, size in bytes and SHA-256.

## Prepare a pack release

Run `pack_assets.py` with Python 3 and the game data directory. For example:

```powershell
python launcher/pack_assets.py --data "C:\path\to\Dungeons\data" --output "C:\path\to\release-packs" --catalog launcher/catalog.json --version 1.0.0 --tag launcher-packs-v1 --edition er-3.9.2
```

The output contains the three `.erpack` files and the updated catalog. Attach
the `.erpack` files as assets of the matching GitHub Release. Commit and push
the generated catalog after the release assets are publicly downloadable.
Keep the `.erpack` files out of the Git history.

The launcher verifies each archive's size and SHA-256. It installs new
files under `Dungeons/data`, leaves identical files in place and preserves
local files with different contents. Conflicts are listed in the Grimrock log.
The format carries the game-relative `languages` and `acting` paths.
