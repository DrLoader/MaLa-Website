title: Add another emulator
menu: Add another emulator
order: 10

MaLa runs any emulator that can start a game from a command line: console emulators, computer emulators, pinball, laserdisc, even PC games. This page takes you from a working emulator to a working game list, then covers what to check when a game won't start. Every setting is described on [Other Emu Config](/help/2.0/options/other-emulators/).

## 1. Start a game without MaLa {#test}

MaLa can only pass on a command you already know works. Open a command prompt in the emulator's folder and start one game by hand, with the full path to the game file:

`snes9x-x64.exe "D:\Roms\SNES\Super Mario World.sfc"`

Try it until the game starts and the emulator closes again the way you want. Note exactly what you typed: the options, and whether the path needed quotes. Some emulators need quotes around the path, others refuse them.

## 2. Add the emulator in MaLa {#add}

1. Right-click anywhere in MaLa and choose **Options**, then the **Other Emu Config** tab.
2. Press **New** and give the emulator a name. The name matters later for its own layout (see [one layout per emulator](/help/2.0/how-to/layouts/#per-emulator)).
3. **Executable**: the emulator's program.
4. **Rom path**: the folder the games are in. Tick **Search in subfolders** if they are in folders below it.
5. **Rom extensions**: the file types that count as games, without dots, separated by commas: `sfc,smc`.

## 3. Write the command line {#command-line}

The command line is everything you typed after the program name, with the game's path replaced by placeholders:

| You typed | Command line in MaLa |
|---|---|
| `"D:\Roms\SNES\Super Mario World.sfc"` | `"%path%\%rom%.%ext%"` |
| `-fullscreen "D:\Roms\SNES\Super Mario World.sfc"` | `-fullscreen "%path%\%rom%.%ext%"` |
| `D:\Roms\SNES\Super Mario World.sfc` (no quotes) | `%path%\%rom%.%ext%` |

`%path%` is the folder the game is in, `%rom%` the file name without its extension, `%ext%` the extension. All the placeholders are on the [reference page](/help/2.0/reference/#placeholders).

> TIP: **Presets** has ready-made command lines for 63 common emulators. Pick yours, then compare it with your test from step 1. Emulator versions change their options, so your own test wins.

MaLa passes the command line to Windows exactly as you write it, quotes and all, and starts the emulator in its own folder.

## 4. Collect the games {#games}

1. Set **Window state** to **Normal** for now, so you can see any message the emulator shows.
2. Press **OK**.
3. Switch to the new emulator in MaLa and choose **Refresh main game list** from the MaLa menu. MaLa lists every file in the Rom path with one of your extensions in the emulator's **All Games** list.
4. Start a game. When it works, set **Window state** the way you want it.

To make smaller lists (favourites, a genre, the games that work well), add a list on the [Game Lists](/help/2.0/options/game-lists/) tab and fill it with the [Game List Editor](/help/2.0/game-list-editor/).

## When a game won't start {#troubleshooting}

### Compare the command MaLa used with your test {#read-the-log}

MaLa writes the exact command it ran to its log:

1. On [[Options > Credits, Help and Logging]], set **Logging Level** to **Debug** and press OK. (A MaLa beta is always at Debug.)
2. Start the game from MaLa.
3. Open `MaLa.log` in MaLa's folder and look near the end for the line that starts `Starte: Command Line =`.

Put that command next to the one that worked in step 1. The difference is nearly always quotes, a missing option or a wrong folder. If Windows could not start the emulator at all, a line starting `[Emulator] LAUNCH FAILED` says why.

### The emulator starts, then closes straight away {#closes}

Run the same game at the command prompt again. With **Window state** on **Normal** the emulator's own message usually says what is missing: a BIOS file, a setting, or a game file it can't read.

### The emulator has no way to quit back to MaLa {#no-exit-key}

Give it one with a hotkey. On the emulator's **Options** tab, tick **Use hotkeys**, open **Edit hotkeys** and add a key that closes the emulator, or one that sends a different key -- for example Esc sent on as Alt+F4. See [hotkeys](/help/2.0/options/other-emulators/#options).

### Batch files and PC games {#batch-and-pc-games}

- A **batch file** can start anything you can type at a command prompt. Leave **Executable** empty, use `bat` as the extension, and put one batch file per game in the Rom path.
- **PC games**: put shortcuts (`.lnk`) to the games in a folder and use `lnk` as the extension, with `%rom%` as the command line.

### Still stuck? {#help}

Email `MaLa.log` from a Debug run to [malatesters@malafe.net](mailto:malatesters@malafe.net), with the command that works at the command prompt and the emulator's name and version. See [Sending a log](/help/2.0/faq/#log).
