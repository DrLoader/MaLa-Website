title: The MaLa Tree
menu: The MaLa Tree
order: 40

> NOTE: The Tree Editor has been redesigned for MaLa 2.0. This page will be updated to match.

The tree is a menu for your cabinet: instead of stepping through emulators and game lists, players pick from menus and sub-menus -- *Arcade*, *Nintendo 64*, *Jukebox* -- down to a game list. With good menu pictures in a menu layout it looks great.

<p><img src="/images/menu01.jpg" alt="A tree menu in MaLa" style="max-width:32%;border:1px solid var(--border)"> <img src="/images/menu02.jpg" alt="A tree menu in MaLa" style="max-width:32%;border:1px solid var(--border)"> <img src="/images/menu03.jpg" alt="A tree menu in MaLa" style="max-width:32%;border:1px solid var(--border)"></p>

## Making a tree {#making}

![The Tree Editor](tree-editor.png)

1. In Options, go to [[GUI > Layout]] and click **Edit Tree**. That opens the Tree Editor (`MalaTree.exe`, also in the MaLa folder).
2. Build the menus: each menu has nodes, and each node opens another menu, an emulator's game list or the jukebox.
3. Save, then tick **Use tree** on [[GUI > Layout]].

## Using the tree {#using}

- **Start game** opens the selected node (or starts the game, in a game list).
- **Exit Menu/MaLa** goes up one level.
- The previous / next game list and emulator keys do nothing in tree mode.

## Menu pictures {#menu-pictures}

Each node can show a picture. Put them in the **Tree menu snaps** folder ([[GUI > Layout]]), named `menutitle_nodename` with `.png`, `.jpg`, `.gif` or `.bmp`:

| Menu | Node | Picture |
|---|---|---|
| MaLa Menu | Arcade | `mala menu_arcade.png` |
| MaLa Menu | N64 | `mala menu_n64.png` |
| MaLa Menu | Jukebox | `mala menu_jukebox.png` |
| Nintendo 64 | Favorite | `nintendo 64_favorite.png` |
| Nintendo 64 | All Games | `nintendo 64_all games.png` |

## More examples {#examples}

<p><img src="/images/menu04.jpg" alt="An arcade tree menu" style="max-width:48%;border:1px solid var(--border)"> <img src="/images/menu05.jpg" alt="An arcade tree menu" style="max-width:48%;border:1px solid var(--border)"></p>
<p><img src="/images/menu06.jpg" alt="An arcade tree menu" style="max-width:48%;border:1px solid var(--border)"> <img src="/images/menu07.jpg" alt="An arcade tree menu" style="max-width:48%;border:1px solid var(--border)"></p>
