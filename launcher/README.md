# Eternal Recurrence launcher catalog

`catalog.json` lists installable editions and optional packs. The launcher
reads it from the `main` branch. Keep visible labels in plain ASCII.

- Each edition has an ID, a version, and its internal Grimrock save version.
  Recent launchers install every edition as `Eternal Recurrence - GitHub.dat`.
  Older launchers still read the edition's `fileName` field.
- Each pack has its own version, language, flag, label and explicit list of
  compatible edition IDs. French voices require the French translation.
- Each download specifies its release URL, size in bytes and SHA-256.

## Prepare a pack release

Run `pack_assets.py` with Python 3 and the game data directory. For example:

```powershell
python launcher/pack_assets.py --data "C:\path\to\Dungeons\data" --output "C:\path\to\release-packs" --catalog launcher/catalog.json --version 1.1.0 --tag launcher-translations-v2 --edition er-3.10 --pack translation-fr --pack translation-es
```

The output contains the `.erpack` files and the updated catalog. Use
`--pack translation-fr` or `--pack translation-es` to build a single translation
and retain the other entries from the input catalog. Repeat `--pack` to build
several selected packs. Select an edition with bitmap font support for the
current French and Spanish packs.

Attach the `.erpack` files as assets of the matching GitHub Release. Commit and
push the generated catalog after the release assets are publicly downloadable.
Keep the `.erpack` files out of the Git history.

The launcher verifies each archive's size and SHA-256. The format carries
game-relative `languages` and `acting` paths under `Dungeons/data`.

With **Remove old files? Yes**, the launcher prepares a translation in a temporary
directory before replacing the selected ER language directory and marker.
For voices, it replaces matching files and removes obsolete WAV files only
from voice directories identified by a `.voice` file in the incoming pack. ER
and Magic of Grimrock share those voices.

With **No**, the launcher installs new files and keeps existing files with
different contents until the player chooses **Update all**. The Grimrock log
lists conflicts.

## Translation font resources

A translation keeps its language marker at the root and its text files in the
language directory. That directory can contain `language.ini` with
`encoding=windows-1252`, `ui=ui_bold`, and `scroll=scroll_italic`.
Each font name refers to a matching `.dds` atlas and `.metrics` file
in `fonts/` under the language directory. Metric rows use character bytes
in the declared Windows code page. Both files are carried by the translation pack.
