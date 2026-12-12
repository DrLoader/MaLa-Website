title: Get and install layouts
menu: Get and install layouts
order: 20

A layout is what MaLa looks like: the background, where the game list, pictures and videos go, the fonts and colours. A layout is a `.mll` file plus its pictures.

## Where to get layouts {#where}

- The [Layouts page](/layouts.html) on this site has over 60 layouts made by the MaLa community, each with screenshots and a download.
- Make your own, or change one you have, with the layout editor, `MalaLayout.exe` in MaLa's folder.

## Install a layout {#install}

MaLa looks for layouts in the **layout folder** set on [[Options > GUI > Layout]]. If that is empty, the layout folder is MaLa's own folder.

1. Unzip the download somewhere you can see it first.
2. Put the `.mll` file straight into the layout folder. MaLa only lists `.mll` files that are directly in it, not in folders below it.
3. Put the pictures where MaLa will look for them (next section).
4. If the download has font files (`.ttf`), install them: right-click each one and choose **Install**.
5. In MaLa, open [[Options > GUI > Layout]] and pick the layout from **Available layouts**.

## Where the pictures go {#pictures}

This is the most common layout problem: the layout loads, but the background or logo is missing. It depends on one tick on [[Options > GUI > Layout]], **Layout files are located in a folder with the same name as the layout**:

| The tick is... | The pictures for `Neon.mll` go in... |
|---|---|
| **On** (the default) | a folder called `Neon` inside the layout folder |
| **Off** | the layout folder itself, beside the `.mll` |

So, with the tick on and MaLa's own folder as the layout folder:

| File | Goes in |
|---|---|
| `Neon.mll` | `MaLa\` |
| `background.png`, `logo.png`... | `MaLa\Neon\` |

Downloads are packed in different ways. Some have the `.mll` inside the picture folder: move the `.mll` up one level, into the layout folder. Some have no folder at all: make one with the layout's name and put the pictures in it.

> NOTE: MaLa finds a layout's pictures by their file names only. A folder written inside the layout file is ignored, so a layout made on another PC works as long as its pictures are where the table above says.

## One layout per emulator or game list {#per-emulator}

MaLa can change layout by itself when you switch emulator or game list. Turn on **Auto layout switch** on [[Options > GUI > Layout]] and name the layouts after the emulator, or the emulator and the list, as MaLa shows them: `mame.mll`, `mame_shooter.mll`, `snes.mll`. The full rules are in [Layout names for Auto layout switch](/help/2.0/options/gui/#layout-switch).

## The background or pictures are still missing {#missing}

- Check the **layout folder** on [[Options > GUI > Layout]] is the folder you put the files in. After copying a MaLa 1.x folder it may still point into the old install.
- Check the tick and the folder name match (the table above). The folder name must be the layout's name exactly.
- Check the pictures' file names haven't changed, for example by unzipping into a folder that renamed them.
- Game pictures (snapshots, marquees, videos) are a different thing: they come from the folders on [[Options > MAME Config > Pictures and Videos]]. See [No pictures or videos](/help/2.0/faq/#no-pictures).
- `MaLa.log` names every layout picture it could not find, once, when the layout loads.
