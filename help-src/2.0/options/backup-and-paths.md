title: Backup / Paths
menu: Backup / Paths
order: 90

The **Backup / Paths** tab makes and restores backups of your MaLa setup, and changes how the paths in your settings are stored.

![Backup / Paths, the Paths page](backup-and-paths.png)

## Backup {#backup}

Type a **Name** (and a **Comment** if you like) and click **Backup**. Make one before big changes, or before installing a new version.

A backup saves MaLa's settings, game lists, layouts, tree, filter sets, controller setups, LCD screens and LED setup: everything MaLa keeps in its own folder, including the Info pages, `emulator_presets.ini`, and the settings of the Layout Editor and Attract Mode Editor. Hover over the **Backup** button for the full list of files.

It does **not** save pictures, videos, sounds, music files, LED game files, plugins, MAME, or anything outside the MaLa folder.

Backups are kept in the `backups` folder in MaLa's folder. **Delete** removes the selected backup.

## Restore {#restore}

Pick a backup and click **Restore**. MaLa puts the saved files back and restarts. **Show selection** lets you restore only some of them (MaLa settings, MAME files, other emulators, LCD, LED, controller setups, layouts, filter sets, the tree, and the editors' settings).

## Paths {#paths}

**Saved paths now** counts the paths in your settings that are relative (to MaLa's folder) and full.

| Button | What it does |
|---|---|
| **Make all paths relative** | Stores every path inside MaLa's folder relative to it, so the whole folder can be moved or renamed and keep working. Paths on other drives are never changed. MaLa 1.x can't read relative paths. |
| **Make all paths full** | The opposite: full paths everywhere. |
| **Use this install's folders** | For a folder copied from another MaLa install: points every setting that still uses the other install at the same folder in this one, wherever it exists here, then restarts MaLa. Anything without a match is left for you to change. |

Each button makes a backup first, so you can undo it with **Restore**.

**Remind me when I change a path** reminds you about this page when you change a folder elsewhere in Options.

### When MaLa says a setting points into another MaLa install {#old-paths}

After you copy a MaLa folder (from 1.x, say), your settings still name the old folder. MaLa checks at every start, and if any of them points into another MaLa install it shows a window about it. Click **Use this install's folders** here to fix it.

If your setup uses another install's folders on purpose, tick **No old-paths notice at startup** (or "Don't show this again" in the window). That covers the paths you have now; a new or changed one brings the notice back.
