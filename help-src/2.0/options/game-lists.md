title: Game Lists
order: 50

The **Game Lists** tab manages the game lists of each emulator. Pick the **Emulator** at the top; the list below it shows its game lists. **New** makes a new, empty list; **Delete** deletes the selected one.

**All Games** is built by MaLa from the games it finds (for MAME, from `mame.xml` and your ROM folder). Your own lists hold the games you add to them, with the **Add game** key or the Game List Editor.

![The Game Lists tab](game-lists.png)

## Games {#games}

| Setting | What it does |
|---|---|
| **Display name** | The list's name as the layout shows it. |
| **Sort by** | **Name**, **Rom**, **Genre** or **Play count**. |
| **Count** | How many games the list holds. |
| **Edit game list...** | Opens the Game List Editor (`MalaGamelist.exe`) for this list. |
| **Update game metadata in all lists** | Refreshes the details (names, years, genres...) stored in every list, for example after updating MAME. |

## Hiding a list {#hidden}

Any list, All Games and Most played included, can be hidden: pick it and tick **Hide this list**. Hidden lists show grey, with "(hidden)", here in Options. MaLa won't hide the last visible list.

- **Leave hidden lists' games out of All Games and Most played** (on by default) keeps those games out of the two big lists too. Only the screen is affected: the files are not changed, so refreshing the game list or updating MAME doesn't bring the games back.
- **Reveal key** / **Reveal button**: a key or joystick button that shows everything until you press it again or restart MaLa.

Hidden lists keep things out of the way; they are not a lock.

## Most Played List {#most-played}

**Use most played game list** keeps a list of the games you play most, up to **Max games in list**. **Clear All Games From List** empties it.
