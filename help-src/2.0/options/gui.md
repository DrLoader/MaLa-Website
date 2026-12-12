title: GUI
order: 30

The **GUI** tab sets how MaLa looks and behaves: the layout, pictures and videos, filters, what happens when MaLa starts and exits, when a game starts, the screensaver, the display and the Info window.

## Layout {#layout}

![The GUI tab, Layout](gui.png)

| Setting | What it does |
|---|---|
| **Layout folder** | The folder your layout files (`.mll`) and their pictures are in. Empty means MaLa's own folder. |
| **Available layouts** | The layouts found in the layout folder. Pick the one to use. Layouts are made and edited with `MalaLayout.exe`. |
| **Layout files are located in a folder with the same name as the layout** | Each layout's pictures are in a subfolder named after the layout (for example `Neon\` for `Neon.mll`). |
| **Auto layout switch** | Switch layout automatically: **Emulator** uses `emulatorname.mll` when you switch emulator; **Gamelist** uses `emulatorname_gamelistname.mll` when you switch game list. |
| **Disable layout animation** | Turns off all layout animation. Use it on a slow computer. |
| **Use sounds from layout** / **Use background music from layout** | Use the layout's own sounds and music instead of those on [Sounds and Music](/help/2.0/options/sounds-and-music/). |
| **Use tree**, **Tree menu snaps**, **Edit Tree** | Tree mode: browse your games through a menu tree instead of flat game lists. **Edit Tree** opens `MalaTree.exe`. |

### Layout names for Auto layout switch {#layout-switch}

Name the layouts after the emulator and game list (as MaLa shows them), in lower or upper case:

| Layout file | Used for |
|---|---|
| `mame.mll` | Every MAME game list |
| `mame_all games.mll` | MAME, the All Games list only |
| `mame_shooter.mll` | MAME, a list called Shooter |
| `c64_all games.mll` | An emulator called C64, its All Games list |
| `jukebox.mll` | The MP3 jukebox |

If there's no layout for the list, MaLa tries the emulator's layout, then `standard.mll`.

> IMPORTANT: MaLa finds a layout's pictures by file name in the **layout folder**, whatever folder the layout file itself names. If a layout's background or logo is missing, check the layout folder first. After copying a MaLa 1.x folder, make sure it points into your new install, not the old one. Installing a downloaded layout: [Get and install layouts](/help/2.0/how-to/layouts/).

## Options {#options}

Three sub-tabs.

### Display Delay (for faster scrolling) {#display-delay}

**Enable display delay** waits a moment (**Delay (ms)**) before showing pictures, text and videos while you scroll, so scrolling stays fast. The **Exceptions** are updated at once even with the delay on (Text is recommended). **Video display delay** adds an extra wait before videos start.

### Pictures and Video {#pictures-and-video}

| Setting | What it does |
|---|---|
| **Show pictures** | Show snaps, marquees, control panels and definable pictures. Off means none are shown, anywhere. |
| **Show videos** | Show game videos and layout videos. Off means no videos at all. |
| **Disable video sound** | Videos play silently. |
| **Keep aspect ratio of pictures / videos** | Don't stretch pictures or videos to fill their box. |
| **Picture Quality** | How pictures are scaled: faster or smoother. |
| **Play Video Once (do not loop) then** | Play a video once, then **Hide** it or **Freeze** on the last frame. |

> NOTE: A test install with **Show videos** off looks exactly like a broken video player. Check these two boxes first when pictures or videos are missing.

### Gamelists / Misc {#gamelists-misc}

**Wrap games and gamelists** and **Wrap emulators** go round from the end of a list to the start. **Track selected game list and game** starts MaLa where you left it. **Remove brackets from names** hides bracketed text, such as `(US)`, in the list (the files are not changed). **Rotate clockwise on vertical orientation** sets which way MaLa turns.

## Filter {#filter}

Up to four filters choose which games the game list shows. Change them at any time from the MaLa menu. Filter on genre, orientation, manufacturer, year, number of players, control type, screen type, BIOS, or master/clone (genres need `catver.ini`, controls `controls.ini`, players `nplayers.ini`: see [MAME Config](/help/2.0/options/mame/#additional)). The box beside each filter preselects a value. **Save as filter set** keeps the current choice under a name; **Delete filter set** removes one. If a game list looks too short, check no filter is set here.

![GUI, Filter](gui-filter.png)

## MaLa Start {#start}

| Setting | What it does |
|---|---|
| **Start game on mala start** | Starts a game as soon as MaLa starts: the **Emulator**, **Game list** and **Game** you choose, a **random game**, or the **last played game**. |
| **Play video on MaLa start** | Plays a video once when MaLa starts. |
| **Start with windows** | Starts MaLa when Windows starts (an entry in the Windows registry). MaLa 2.0 switches this on the first time it starts; untick it if you don't want it. |
| **Start MaLa sooner: don't let Windows delay startup apps** | Windows holds back every startup program for a while after it starts. This turns that wait off, which roughly halved the time to MaLa on our test PC. It affects every startup program for your Windows user, not just MaLa. Unticking it puts the Windows setting back as it was. Only available while **Start with windows** is ticked. |
| **Permit Multiple instances of MaLa to start** | MultiMaLa. Normally off: a second MaLa just stops. |

> TIP: If your cabinet already starts MaLa another way (a shortcut in the Startup folder, or Task Scheduler), switch off one of the two.

## MaLa Exit {#exit}

| Setting | What it does |
|---|---|
| **Exit action** | What happens when you exit MaLa: **Quit** to Windows, or **Shutdown**, **Standby** or **Hibernate** the PC. |
| **Use alternative shutdown method** | Uses `shutdown.exe`. Only if the normal shutdown doesn't work on your PC. |
| **Run application on exit** | Runs a program when MaLa exits. |
| **Disable exit function in GUI** | Stops players exiting MaLa by accident. |
| **Confirm Exit** | Asks before exiting. |

> TIP: If MaLa ever stops responding, hold **Ctrl+Q** for about a second. MaLa closes and shows the Windows taskbar again.

## Game Start/Quit {#game-start}

| Setting | What it does |
|---|---|
| **Pause background music on game start** | Music stops while you play and carries on after. |
| **Use fullscreen starting picture instead of starting window** | Shows a full-screen picture (**Horizontal** and **Vertical**) as a game starts, or the layout's own with **Use pictures from layout**. |
| **Sleep Before Start** | Waits (**Sleep time (ms)**) before starting the game, so the starting picture can be seen. Ticking the starting picture ticks this too: on a modern PC the game covers the picture almost at once. |
| **Reorder layout after game quit** | Redraws the layout when you come back from a game. Only if the layout looks muddled after a game. |

## Screensaver {#screensaver}

**Use screensaver** starts it after the number of seconds you set (300 = 5 minutes). On **Files**, choose **Pictures** or **Video** from your own folders, or those of the selected **Emulator** or **Gamelist**. On **Options**: how long each picture shows, random order, video sound, a watermark on videos, and stretching to full screen. **Send plugin event only** tells plugins the screensaver started without showing it.

The screensaver never starts while a game is running.

## Display {#display}

**Misc:**

| Setting | What it does |
|---|---|
| **Disable splash screen** / **Splash time** | The MaLa logo when MaLa starts. |
| **Show windows taskbar** | Keep the taskbar visible. Normally off on a cabinet. |
| **Lo res mode** | For screens below 640 x 480. |
| **Change desktop resolution to layout size** / **change resolution to** | Switches the screen resolution while MaLa runs: to a fixed-size layout's size, or to a size you choose. A layout with no fixed size leaves the resolution alone. **Restore desktop resolution on options dialog** switches back while Options is open. |
| **Display Options in center of screen** | Where the Options window opens. |
| **Use modern VCL Style** | A visual style for Options and MaLa's other windows (needs Windows 10 or later; restart MaLa to apply). The game list and layout are never styled. |

**Fades:** fade in and out when MaLa starts and quits, when you switch list or emulator, and for the menu and Info window -- **None**, **Fast** or **Slow**, with the two speeds set below.

## Info Window {#info-window}

The Info window shows pages of information about the selected game. **Info window size** is a share of the screen. On **Mame Pages** and **Other Emus Pages**, add (**New**), remove (**Del**) and reorder the pages. A page can show **History**, **Controls**, **Recommended Games**, **Hi Score** or one of the game's pictures. History and Controls need the files on [MAME Config](/help/2.0/options/mame/#additional).
