title: MaLa 2.0 help
menu: Help home
order: 10

This is the help for **MaLa 2.0** on Windows 10 and 11. The **Help** button in MaLa's Options window brings you straight to the page for the tab you are on.

> TIP: New to MaLa, or no games showing yet? Start with [Getting started](/getting-started.html): it takes you from MAME to a working game list in about 15 minutes.

## Where to start {#start}

| If you want to... | Go to |
|---|---|
| Set MaLa up for the first time | [Getting started](/getting-started.html) |
| Upgrade from MaLa 1.x | [Upgrading from MaLa 1.x](#upgrade) below |
| Fix a problem | [Troubleshooting and FAQ](/help/2.0/faq/) |
| Add an emulator other than MAME | [Add another emulator](/help/2.0/how-to/add-an-emulator/) |
| Get and install a layout | [Get and install layouts](/help/2.0/how-to/layouts/) |
| Look up a setting | The Options pages below, one for each tab |
| Build a menu tree | [The MaLa Tree](/help/2.0/tree/) |
| Edit a game list by hand | [The Game List Editor](/help/2.0/game-list-editor/) |
| Make or change a layout | [The Layout Editor](/help/2.0/layout-editor/) |
| Design LED light shows for your control panel | [MalaAttractLED](/help/2.0/attract-led/) |
| Look up a placeholder or a file | [Placeholders and files](/help/2.0/reference/) |

## The Options window {#options}

Right-click anywhere in MaLa and choose **Options**. Use a mouse and keyboard here; the joystick is for playing. Each tab has its own help page:

| Tab | What it sets |
|---|---|
| [MAME Config](/help/2.0/options/mame/) | Where MAME, your ROMs and mame.xml are; pictures, videos and extra files for MAME games |
| [Other Emu Config](/help/2.0/options/other-emulators/) | Every emulator other than MAME: program, ROM folder, command line, pictures |
| [GUI](/help/2.0/options/gui/) | Layouts, display, filters, what happens when MaLa starts and exits, the screensaver, the Info window |
| [Controller](/help/2.0/options/controller/) | Keys, joysticks, mouse, controller mapping and keyboard encoders |
| [Game Lists](/help/2.0/options/game-lists/) | Your game lists, Most played, hiding lists |
| [Sounds and Music](/help/2.0/options/sounds-and-music/) | Volume, event sounds, background music and the MP3 jukebox |
| [Hardware](/help/2.0/options/hardware/) | LED and LCD boards, LED attract mode |
| [Screens](/help/2.0/options/screens/) | Multi-screen cabinets (coming in a later version) |
| [Backup / Paths](/help/2.0/options/backup-and-paths/) | Backups, Restore, and where your paths point |
| [Event Plugins](/help/2.0/options/plugins/) | Plugins that react to what MaLa does |
| [Credits, Help and Logging](/help/2.0/options/logging/) | MaLa.log and how much it records |

Press **OK** to keep your changes or **Cancel** to throw them away. Some changes ask to refresh the game list, and a few (marked in Options) need MaLa to restart.

## Upgrading from MaLa 1.x {#upgrade}

Install MaLa 2.0 in a **copy** of your MaLa 1.x folder, never over it. The Read Me First in the download explains each step. In short:

1. Copy your whole MaLa folder somewhere new, for example `C:\MaLa2`.
2. Copy everything in the zip's `MaLa2_00` folder into the copy.
3. Start `MaLa.exe` from the copy. It saves your 1.x files in a `v1_backup` folder before it changes anything.
4. If MaLa says some settings still point into your old MaLa folder, use [[Options > Backup / Paths > Paths]] **Use this install's folders**. See [Backup / Paths](/help/2.0/options/backup-and-paths/#paths).

Keep the old folder until you are happy with 2.0: MaLa 1.x cannot read every file MaLa 2.0 writes.

## The companion tools {#tools}

These come in the same download, next to `MaLa.exe`. Each has its own page: [Game List Editor](/help/2.0/game-list-editor/), [Layout Editor](/help/2.0/layout-editor/), [MalaAttractLED](/help/2.0/attract-led/), [Tree Editor](/help/2.0/tree/), [MaLa Control](/help/2.0/mala-control/), [Plugin Tester](/help/2.0/plugin-tester/) and [MaLaMultiMon](/help/2.0/multimon/).

| Program | What it does |
|---|---|
| `MalaGamelist.exe` | [Game List Editor](/help/2.0/game-list-editor/) (also opened from [[Options > Game Lists]]) |
| `MalaLayout.exe` | [Layout Editor](/help/2.0/layout-editor/) |
| `MalaAttractLED.exe` | [MalaAttractLED](/help/2.0/attract-led/): LED light shows for your control panel |
| `MalaTree.exe` | [Tree Editor](/help/2.0/tree/) (also opened from [[Options > GUI > Layout]]) |
| `MaLaControlCmd.exe` | [MaLa Control](/help/2.0/mala-control/): control a running MaLa from a script, a shortcut or a Stream Deck button; `MaLaControlCmd.exe --help` lists the commands |
| `MaLaControlGui.exe` | [MaLa Control](/help/2.0/mala-control/): the same controls as buttons |
| `MaLaPluginTester.exe` | [Plugin Tester](/help/2.0/plugin-tester/): tests event plugins (for plugin writers) |
| `MaLaMultiMon.exe` | [MaLaMultiMon](/help/2.0/multimon/): screen setup for multi-screen cabinets (a preview) |

Close MaLa before you use the Layout Editor or MalaAttractLED, then start MaLa again. The Game List Editor and the Tree Editor can be opened from MaLa's Options while MaLa runs. Use the 2.0 tools with MaLa 2.0, and keep your old 1.x tools with your old folder.

## Getting help from a person {#contact}

Email [malatesters@malafe.net](mailto:malatesters@malafe.net), or post in the [MaLa board on the BYOAC forum](http://forum.arcadecontrols.com/index.php/board,43.0.html). For a problem, attach `MaLa.log` from MaLa's folder: see [Credits, Help and Logging](/help/2.0/options/logging/).
