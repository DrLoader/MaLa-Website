title: The Game List Editor
menu: Game List Editor
order: 50

> NOTE: The Game List Editor has been redesigned for MaLa 2.0. This page will be updated to match.

The Game List Editor (`MalaGamelist.exe`, in the MaLa folder) builds and edits your game lists. Open it from [[Options > Game Lists]] (**Edit game list...**), or start it from the MaLa folder with MaLa closed.

The left side shows all the games for the selected emulator. The right side is the list you are editing.

![The Game List Editor: all games on the left, your list on the right](game-list-editor.png)

## Adding games {#adding}

- Double-click a game on the left, drag games across, or select them and click the arrows between the two lists.
- **Add selection** (MAME): add games by genre, control type and so on.
- **Add by name content**: add every game whose name contains some text, such as `(Japan)` or `[U]`.

## Editing games {#editing}

- Double-click a game in your list to change its name, ROM path and extension.
- **Replace part of name**: search and replace part of many game names in one step.

## Removing games {#removing}

- Right-click your list and choose **Delete**.
- **Remove selection** (MAME): remove games by genre, control type and so on.
- **Remove by name content**: remove every game whose name contains some text.

## Saving names {#saving-names}

Your name changes can be saved to a names file (`.mln`), then loaded into other lists to give the same games the same names -- handy after building a new list. On a very big list this can take a while.

## Saving {#saving}

Save writes the list safely: if the save fails, the file on disk is left as it was, and the editor tells you. Restart MaLa (or say Yes when Options asks to refresh) to see the change.

> NOTE: Use the 2.0 Game List Editor with MaLa 2.0. The 1.x editor can't read every file MaLa 2.0 writes.
