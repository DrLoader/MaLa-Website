title: Controller
order: 40

The **Controller** tab sets which keys, joystick buttons and mouse movements do what in MaLa. A keyboard encoder (I-PAC and similar) sends keys, so set it up on the **Keyboard** sub-tab.

## Keyboard {#keyboard}

![Controller, Keyboard, Basic: key set 1 as it comes](controller.png)

MaLa has four key sets (**Set** 1-4), for example one per player position (see [Controller Mapping](#mapping)).

**To set a key:** click the box (it turns grey while it waits), then press the key. For a shifted key, hold the **'Shift' key** and press the other key. Right-click a box to clear it.

**Basic:** move one game (**1 up** / **1 down**) or several (**X up** / **X down**), one letter up or down, **Start game**, **Exit Menu/MaLa**, open and close the MaLa menu and choose in it, previous and next game list and emulator. The list and emulator keys don't apply in tree mode.

**Advanced:** volume and songs, the Info window (open, previous and next page), random game, add the game to another list or remove it from this one, and screen orientation (switch, flip, or turn to 0, 90, 180 or 270 degrees).

**External applications:** up to three programs started by a key, each for MAME, other emulators or the jukebox.

**Options:** **Key polling** (raise it if the list scrolls too fast), **Use key for options dialog** (opens Options from a key instead of the right mouse button), and **Use scrolling acceleration**.

The **'Shift' key** box sets a key that gives every other key a second job while held (shifted keys show in blue).

## Default keys {#default-keys}

Set 1 out of the box. The 'Shift' key is **Left Ctrl** (Player 1 Button 1 on most keyboard encoders). Keys not listed are unassigned, so they can't clash with your encoder.

| Action | Key | Arcade equivalent |
|---|---|---|
| One game up / down | Up / Down | Player 1 Up / Down |
| X games up / down | Shift + Up / Down | P1 Button 1 + Up / Down |
| Previous / next game list | Left / Right | Player 1 Left / Right |
| Previous / next emulator | Shift + Left / Right | P1 Button 1 + Left / Right |
| Start game | 1 | Start 1 |
| Start a random game | Shift + 1 | P1 Button 1 + Start 1 |
| Open / close the MaLa menu | 2 | Start 2 |
| Choose in the menu | 1 | Start 1 |
| Exit MaLa (it asks first) | Esc | -- |
| Open / close the Info window | Left Alt | Player 1 Button 2 |
| Next Info page | Space | Player 1 Button 3 |

The joystick has no buttons assigned until you set them.

## Joystick {#joystick}

Tick **Use joystick** (and **Use multiple Joysticks/Gamepads** for more than one), then choose a button or direction for each action on **Basic** and **Advanced**, as for the keyboard.

- **Check** shows which buttons and directions Windows reports as you press them. Use it to find a button's number. **Open Windows Control Panel** opens Windows' own game controller settings.
- **Options:** **Joystick polling**, **Joystick deadzone** (how far the stick must move before it counts) and scrolling acceleration.
- The **'Shift'** button works like the keyboard Shift key; or choose **Use Keyboard Shift** to share the keyboard's.

MaLa's own windows (the menu, the Info window, the exit question) also work from the joystick.

## Mouse {#mouse}

**Use mouse to scroll gamelist** -- for a trackball or spinner. **Reverse axis**, **Exchange axis**, polling and acceleration tune it. **Use 'shift' key + mouse move** jumps several games at a time. **Left Click Starts Game** starts the selected game with a click.

## Options {#options}

- **Controller setups:** **Save** keeps the whole controller setup under a name, **Load** brings one back, **Delete** removes it. A setup can be linked to a MAME controller file (**Associated mame controller file**).
- **Up interval / Down interval:** how many games **X up** and **X down** move. **Use one page for interval** moves one screen of the list; **Use letters instead interval** jumps to the next letter.
- **Start game after random select:** the random-game key starts the game, not just selects it.

## Controller Mapping {#mapping}

![Controller, Controller Mapping: a key set for each side of a cocktail cabinet](controller-mapping.png)

For cocktail and multi-sided cabinets. Give each side of the screen a key set or joystick (**Set**), and optionally a **Gamelist** and a **Command**. With **Use mapping** on, MaLa notices which side is being used (from 1 Up, 1 Down and Start game) and turns the screen to face it. Double-click the screen picture to turn it. **Switch game list** changes the list as well.

## Encoder {#encoder}

**Use keyboard encoder on the fly programming** runs your encoder's programming software to load a different key layout for each emulator or game. Set the **Encoder software**, a **Default config (MaLa)** for MaLa itself, and the **Command line** (placeholders `%config%` and `%rom%`). Per-emulator and per-game config files are set on [MAME Config](/help/2.0/options/mame/#encoder) and [Other Emu Config](/help/2.0/options/other-emulators/#encoder).
