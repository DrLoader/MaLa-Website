title: MaLaMultiMon
menu: MaLaMultiMon
order: 57

MaLaMultiMon (`MaLaMultiMon.exe`, in the MaLa folder) is MaLa's screen setup tool. It tells MaLa which monitor is the **game** screen, and which monitors to use for up to two more screens: **setup**, **marquee** or **video**. It writes only its own file, `MaLaMultiMon.ini`, beside the program, and never changes MaLa's settings.

> IMPORTANT: MaLa 2.0 does not use these settings yet. They are for multi-screen support (Tri-Screen), planned for MaLa 2.1. MaLaMultiMon comes with 2.0 so you can set up and check your screens ahead of time. See [Screens](/help/2.0/options/screens/).

## Getting started {#start}

1. Pick a monitor for each screen. Screen 1 is always the game screen.
2. Press **I** to show each monitor's number on that monitor, or **T** to show test cards.
3. Your changes are saved as you make them.

## Keys {#keys}

| Key | What it does |
|---|---|
| **I** | Identify: shows each monitor's number on that monitor |
| **T** | Test cards on / off |
| **R** | Save a report |
| **C** | Confirm a monitor that was matched by model only |
| **F5** | Scan the monitors again |
| **Esc** | Step back: identify first, then test cards, then close |

## Good to know {#notes}

- MaLaMultiMon recognises monitors by serial number first, then by the port they are plugged into, then by model. If two monitors look the same, it never guesses between them: it tells you.
- **Make main display...** appears when the game screen is not the Windows main display. Most emulators open on the main display. The button changes the main display for this session only, then asks within 15 seconds whether to keep the change. Nothing is kept unless you say so. You don't have to use it: some cabinets keep another main display on purpose.
- **Cloned (mirrored) displays** can't be used. Set Windows to **Extend these displays**, then press **F5**.
- On a low-resolution CRT, the test card's circle can look slightly oval. That comes from the CRT's pixel shape and is not a fault.
- **R** writes `MaLaMultiMon_report.txt`. Send it along with any question about your screens.
