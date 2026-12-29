title: MaLa Control
menu: MaLa Control
order: 55

MaLa Control is two small programs that send commands to a **running** MaLa. They send the same commands a plugin or a script can send. Use them to test a cabinet from your desk, from a script, or from a Stream Deck-style button box.

| Program | What it is |
|---|---|
| `MaLaControlGui.exe` | A window of buttons, one per command. The bar at the bottom shows whether MaLa is running and answering, and what was sent last. |
| `MaLaControlCmd.exe` | The same commands from the command line, for batch files and scripts. If you double-click it, it shows a small menu where you can type commands. |

Both are in the MaLa folder, next to `MaLa.exe`.

![MaLa Control's window of buttons](mala-control.png)

## Getting started {#start}

1. Start MaLa first.
2. Click a button in MaLaControlGui, or run a command with MaLaControlCmd.
3. The status bar shows what was sent.

If MaLa has stopped answering, **Kill MaLa** closes it.

## Commands {#commands}

`MaLaControlCmd.exe <COMMAND> [params]`

| Group | Command | What it does |
|---|---|---|
| Navigation | `NEXT`, `PREVIOUS` | Move the selection one down / up |
| | `PAGE_UP`, `PAGE_DOWN` | One page up / down |
| | `LETTER_UP`, `LETTER_DOWN` | Jump to the next / previous letter |
| | `NEXT_EMULATOR`, `PREV_EMULATOR` | Next / previous emulator |
| | `NEXT_LIST`, `PREV_LIST` | Next / previous game list |
| Game | `START` | Start the selected game |
| | `START_RANDOM` | Start a random game |
| | `QUIT_GAME` | Quit the running game |
| Music | `MUSIC_START`, `MUSIC_STOP` | Start / stop the background music |
| | `MUSIC_NEXT`, `MUSIC_PREV` | Next / previous song |
| Screensaver | `SS_START`, `SS_STOP` | Start / stop the screensaver |
| Orientation | `ROTATE <degrees>` | Rotate to 0, 90, 180 or 270 |
| | `FLIP`, `SWITCH_ORIENT` | Flip / switch the orientation |
| LEDs | `LED <n> ON`, `LED <n> OFF` | Turn one LED on / off |
| | `LED_ALL_ON`, `LED_ALL_OFF`, `LED_RESET` | All LEDs on / off / reset |
| Other | `EXIT` | Shut MaLa down |
| | `KILL [seconds]` | Ask MaLa to exit, and force it closed if it is still running after that many seconds (default 10) |

`MaLaControlCmd.exe --help` lists the commands. `MaLaControlCmd.exe --version` shows the version.

## Exit codes {#exit-codes}

For batch files and scripts:

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | MaLa not found (not running) |
| 2 | Unknown command or bad parameters |
| 3 | `KILL` only: MaLa was force-closed after the wait |
| 4 | `KILL` only: MaLa could not be closed |

## Good to know {#notes}

- While a game is running, MaLa ignores most commands, so a stray command cannot interrupt the game. `QUIT_GAME` still works.
- The **Load hot list** and **Set focus on MaLa** buttons have no effect at present.
- The MaLa download has a `MaLaControlExamples` folder (a batch file, two Python scripts and a read-me) showing scripted use.
