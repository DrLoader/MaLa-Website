title: Other Emu Config
menu: Other Emu Config
order: 20

The **Other Emu Config** tab holds every emulator other than MAME. The list on the left is your emulators: **New** adds one, **Del** deletes the selected one, and the arrows change the order MaLa switches through them.

> IMPORTANT: Before you add an emulator to MaLa, start a game in it from a command prompt, with whatever options it needs. MaLa passes that same command for you; it can't work it out. [Getting started](/getting-started.html#other-emulators) has a worked example with Stella. Step by step, with what to check when a game won't start: [Add another emulator](/help/2.0/how-to/add-an-emulator/).

## Basics {#basics}

![The Other Emu Config tab: your emulators on the left](other-emulators.png)

| Setting | What it does |
|---|---|
| **Name** | The emulator's name in MaLa. |
| **Executable** | The emulator's program. |
| **Rom path** | The folder its games are in. **Search in subfolders** looks in folders below it too. |
| **Rom extensions** | The file types that count as games, separated by commas, without dots: `bin,a26`. |

## Execution {#execution}

| Setting | What it does |
|---|---|
| **Command line** | Everything after the program name in your test command. `%path%` is the ROM folder, `%rom%` the file name without extension, `%ext%` the extension. A common one is `"%path%\%rom%.%ext%"`. |
| **Presets** | Ready-made command lines for 63 common emulators. Pick one, then check it against your own test. You can add your own in `emulator_presets.ini` in MaLa's folder, one `Name=command line` per line; yours are listed first. |
| **Pre commands / Post commands** | Programs to run before the emulator starts and after it closes. Right-click the list to add, edit or remove one. |
| **Window state** | How the emulator's window opens. Use **Normal** while testing. |

MaLa passes the command line to Windows exactly as you type it, quotes and all. All the placeholders are listed on the [reference page](/help/2.0/reference/#placeholders).

### Batch files and PC games {#batch-and-pc-games}

- **Batch files:** leave **Executable** empty, and use `bat` as the ROM extension.
- **PC games:** put shortcuts (`.lnk`) to the games in a folder, use `lnk` as the ROM extension and just `%rom%` as the command line.

After you add an emulator and press OK, switch to it from the MaLa menu and choose **Refresh main game list** to collect its games.

## Options {#options}

**Standard:** the folders for **Snap / Title**, **Marquee Pic**, **CPanel Pic** and **Video** for this emulator, named after each game's file name. Also:

- **Use hotkeys** and **Edit hotkeys** -- keys MaLa watches while the emulator runs. A hotkey can close the emulator, block a key, or send it on as a different key: for example, Esc can become Alt+F4 to close an emulator that has no exit key of its own.
- **Use exit hook** -- works on Windows 98 and ME only. On Windows 10 and 11, use hotkeys.

![The Hotkeys window: here Esc closes the emulator](hotkeys.png)

**Definables:** folders for Definable 1-5, the extra layout pictures, as on [MAME Config](/help/2.0/options/mame/#pictures).

## Encoder {#encoder}

A default keyboard encoder config file for this emulator, and optional per-game config files, as on [MAME Config](/help/2.0/options/mame/#encoder).

## LCD and LED {#lcd-led}

What an LCD shows and which LEDs light while this emulator is selected. LCD and LED use must be switched on on the [Hardware](/help/2.0/options/hardware/) tab first.
