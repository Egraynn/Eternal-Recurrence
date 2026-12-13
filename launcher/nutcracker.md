# Eternal Recurrence for Nutcracker

Use this manual installation for the **Nutcracker (2.3.3)** beta of Legend of Grimrock 2.

## 1. Install Eternal Recurrence

**[Download Eternal Recurrence 3.10 (.dat, 278 MB)](https://github.com/Egraynn/Eternal-Recurrence/releases/download/v3.10/Eternal.Recurrence.3.10.Volcano.Fix.dat)**

With Grimrock closed, put the archive in your `Dungeons` folder as
`Eternal Recurrence - GitHub.dat`. If you are updating a game in progress,
keep the local filename that was used when the save was created.

| Platform | Dungeons folder |
| --- | --- |
| Windows | `Documents\Almost Human\Legend of Grimrock 2\Dungeons` |
| macOS | `~/Library/Application Support/Almost Human/Legend of Grimrock 2/Dungeons` |

On macOS, use **Go → Go to Folder** in Finder to open the path. Create the `Dungeons` folder inside the Grimrock data folder if it is missing.

## 2. Add translations or voices

All four packs are optional. Install the French translation if you use the French voices.

| Pack | Download |
| --- | --- |
| Traduction française | [French translation ZIP][translation-fr] (880 kB) |
| Traducción al español | [Spanish translation ZIP][translation-es] (876 kB) |
| English voices | [English voices ZIP][voices-en] (253 MB) |
| Voix françaises | [French voices ZIP][voices-fr] (477 MB) |

If you already installed an ER translation for the same language, move its old
`fr` or `es` folder out of `Dungeons/data/languages/Eternal Recurrence` before
extracting the new ZIP. This keeps older files with renamed counterparts from
loading alongside the new files. You can recover any custom edits from the
folder you moved.

Open each ZIP and copy its contents into `Dungeons/data`. Create `data` inside
`Dungeons` if needed. The translation ZIPs contain a language marker and a
language folder under `languages/Eternal Recurrence`. The voice ZIPs add files
to `acting/en` or `acting/fr`. These voice folders are shared with Magic of
Grimrock. Keep any custom recordings you want to preserve if your file manager
asks whether to replace them.

## 3. Start the game

Open Grimrock 2 and choose **Custom Dungeon → Eternal Recurrence 3.10**.
If you have multiple copies installed, select the one you just downloaded.
Choose **Francais** or **Espanol** in the language menu to use the corresponding
translation. The voice packs are available in English and French.

[translation-fr]: https://github.com/Egraynn/Eternal-Recurrence/releases/download/manual-packs-v2/ER-translation-fr-1.1.0-manual.zip
[translation-es]: https://github.com/Egraynn/Eternal-Recurrence/releases/download/manual-packs-v2/ER-translation-es-1.0.0-manual.zip
[voices-en]: https://github.com/Egraynn/Eternal-Recurrence/releases/download/manual-packs-v1/ER-voices-en-1.0.0-manual.zip
[voices-fr]: https://github.com/Egraynn/Eternal-Recurrence/releases/download/manual-packs-v1/ER-voices-fr-1.0.0-manual.zip
