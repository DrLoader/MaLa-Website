title: Reference: placeholders and files
menu: Placeholders and files
order: 60

## Command-line placeholders {#placeholders}

MaLa replaces these in a command line before it runs the program.

| Placeholder | Becomes | Where |
|---|---|---|
| `%path%` | The folder the game's ROM file is in | MAME, other emulators, pre and post commands |
| `%rom%` | The ROM name, without extension | Everywhere, including the control panel viewer |
| `%parent%` | The parent ROM of a clone | Everywhere, including the control panel viewer |
| `%ext%` | The ROM file's extension | MAME, other emulators, pre and post commands |
| `%config%` | The encoder config file, with extension | Keyboard encoder programming |

Example for an emulator: `"%path%\%rom%.%ext%"`. MaLa passes your command line exactly as you type it, so put quotes round anything that may contain a space.

## MaLa's files {#files}

Everything MaLa keeps is in its own folder: copying the whole folder copies your setup. [[Options > Backup / Paths]] backs these files up.

| File | Holds |
|---|---|
| `mala.ini` | MaLa's settings |
| `*.mlg` | MAME game lists |
| `*.mlb` | MAME BIOS list |
| `mala.mle` | Your other emulators |
| `*.ml0`, `*.ml1` ... | Game lists of other emulators |
| `*.mll` | Layouts |
| `*.mlt` | The tree |
| `*.mlf` | Filter sets |
| `*.mls` | Controller setups |
| `*.mld` | LCD screens |
| `*.mlx`, `*.mlc` | LED config and LED attract mode (`.mlc` is the MaLa 1.x format; MaLa 2.0 upgrades it and keeps the original) |
| `*.mli` | Info window pages |
| `*.mlj` | Jukebox lists |
| `*.mln` | Game name files from the Game List Editor |
| `*.clc` | MAME command-line conditions (the **Advanced** button on [[MAME Config > Basics]]) |
| `mala.pls` | The background music playlist |
| `selection.ini` | The last selected list and game |
| `Most Played Games.ini` | Play counts for Most played |
| `emulator_presets.ini` | Your own emulator presets (optional) |
| `*.mlp`, `*.pnx`, `*.pnl` | Settings of the Layout Editor and the Attract Mode Editor |
| `MaLaMultiMon.ini` | MaLaMultiMon's screen setup |
| `MaLa.log`, `MaLa.1.log` ... | The log ([Credits, Help and Logging](/help/2.0/options/logging/)) |
| `plugins\*.mplugin` | Event plugins |
| `backups\` | Your backups |
| `v1_backup\` | Your MaLa 1.x files, saved the first time MaLa 2.0 started in a folder copied from 1.x |

## Pictures, videos and music {#formats}

- **Pictures:** PNG, JPG, GIF and BMP.
- **Videos:** AVI, MP4 and animated GIF. No codec packs needed.
- **Music and sounds:** MP3, MP2, MP1, OGG, WAV and AIFF.

## Windows settings MaLa changes {#windows}

Almost nothing outside its folder. Two options change Windows settings for your Windows user: **Start with windows** (a startup entry in the registry; MaLa 2.0 switches it on the first time it starts, and you can switch it off) and **Start MaLa sooner** (Windows' startup delay, only if you tick it; unticking it puts it back). Both are on [[GUI > MaLa Start]].
