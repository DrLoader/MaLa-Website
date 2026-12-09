title: MAME Config
order: 10

The **MAME Config** tab tells MaLa where MAME is, where your ROMs are, and where to find the pictures, videos and extra files for MAME games. Set up the **Basics** first: nothing else works until MaLa can run MAME.

> TIP: Get MAME running a game on its own first (`mame pacman` in a command prompt, in MAME's folder). If MAME can't run a game, MaLa can't either. [Getting started](/getting-started.html#step1) walks through it.

## Basics {#basics}

![The MAME Config tab, Basics](mame.png)

| Setting | What it does |
|---|---|
| **Title** | The name shown for MAME in your layout. |
| **MAME executable** | Your `mame.exe`. Click **...** to pick it; MaLa tells you which MAME it found. **Config** opens `mame.ini` for editing. |
| **Rom info file (XML)** | MAME's list of every game it knows (`mame.xml`). MaLa needs it to build the MAME game list. **Create** makes it for you from your MAME: say Yes when MaLa offers. It takes a minute or two with a modern MAME. Make it again whenever you update MAME. |
| **Rom path** | The folder your ROM zips are in. The number box beside it selects one of up to three ROM folders. **Search in subfolders** looks in folders below it too. |
| **Game Collection Options** | Which games go into All Games when MaLa builds the list: **only games whose ROMs are found**, **only working games**, **only masters** (no clones), and an **exclude** word that leaves out games by description (`japan` drops the Japanese versions). |
| **Dos Window state** | How MAME's console window is shown when a game starts. Use **Normal** while testing, so you can read any error MAME prints; **Minimized** or **Hidden** for everyday use. |
| **Command line** | What MaLa passes to MAME after the program name. Normally just `%rom%`, or `-rp %path% %rom%`. Placeholders: `%path%` (the ROM folder), `%rom%` (the ROM name), `%parent%` (the parent ROM of a clone), `%ext%`. **Advanced** sets extra command-line options for some games only. |

After you change the MAME executable, the XML file or the ROM folder, MaLa asks to refresh the game list when you press OK. Say **Yes**.

## Additional {#additional}

Optional files that add information about each game. Get current copies from the [MAME support files collection](https://github.com/AntoPISA/MAME_SupportFiles) or similar sites.

| File | Used for |
|---|---|
| **Catver.ini** | Genres: the genre filter and LCD screens. |
| **Controls.ini** | Controls: filters and LCD screens. |
| **History.dat** | Game history, shown in the Info window. |
| **Mameinfo.dat** | MAME information, shown in the Info window. |
| **Nplayers.ini** | Number of players: filters, LCD screens and LED lighting by player count. If set, it overrides the player information from controls.ini. |

## Pictures and Videos {#pictures}

The folders MaLa looks in for each game's pictures and videos. Each file is named after the game's ROM name: `pacman.png`, `pacman.mp4`.

| Folder | What goes in it |
|---|---|
| **Snap / Title** | Screenshots or title screens. |
| **Marquee Pic** | Marquee pictures. |
| **Control Panel Pic** | Control panel pictures. |
| **Attract videos** | Game videos: `.avi`, `.mp4` or animated `.gif`. No codec packs needed. |
| **Definable 1-5** | Extra layout pictures (cabinets, flyers, logos...), for layouts that have Definable boxes. The box beside each folder chooses how the files are named. |

> NOTE: If **Show pictures** or **Show videos** is switched off on [[GUI > Options > Pictures and Video]], nothing from these folders is shown, and Options says so beside the folders. Check that first when pictures or videos are missing.

## Options {#options}

| Setting | What it does |
|---|---|
| **Gamelist for horizontal / vertical orientation** with **Auto gamelist switch** | Loads a different game list when you switch the screen orientation (not while controller mapping is on). |
| **Auto rotate** | Rotates for vertical games. **Rotate Mame with MaLa** edits `mame.ini`; **Rotate MaLa with Mame after quitting game** turns MaLa round to match. |
| **Use pictures and videos of master for clones** | A clone with no picture or video of its own uses its parent's. |
| **Search definables in layout path** | Looks for Definable pictures in the layout folder as well. |

## Encoder {#encoder}

For keyboard encoders that can be reprogrammed per game (I-PAC and similar). **Encoder config file** is the default for MAME; tick **Use game based encoder programming** to load a per-game file from **Config files path**, named after the ROM with the **Config file extension** (for example `ipc`). The encoder program itself is set on [[Controller > Encoder]].

## Control Panel Viewer {#cp-viewer}

Runs an external control panel viewer program for the selected game. Set its **Executable** and **Command line** (placeholders `%rom%` and `%parent%`). **Start viewer on game start** shows it as the game starts; **Replace Info Window with viewer** opens the viewer instead of MaLa's Info window.
