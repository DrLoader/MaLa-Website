title: Troubleshooting and FAQ
menu: Troubleshooting and FAQ
order: 20

Most problems have a simple cause. Work down the list for what you see. Still stuck? Send the log (see [the end of this page](#log)).

## Setting up {#setup}

### "Mame XML file not set!" {#xml-not-set}

MaLa doesn't know where MAME is yet. Set **MAME executable** and **Rom info file (XML)** on [[Options > MAME Config > Basics]]. See [MAME Config](/help/2.0/options/mame/#basics).

### The game list is empty {#empty-list}

- Check **Rom path** on [[Options > MAME Config > Basics]] is the folder your ROM zips are in.
- Your ROMs must match your MAME version. Start a game in MAME on its own first (`mame pacman` in a command prompt, in MAME's folder). If MAME can't run it, MaLa can't either.
- MaLa lists only the games whose ROMs it finds. After changing the ROM folder, say **Yes** when MaLa asks to refresh the game list.
- Check the game list isn't hidden ([[Options > Game Lists]], "Hide this list") and that no filter is set ([[Options > GUI > Filter]]).

### Windows says "Windows protected your PC" {#smartscreen}

MaLa isn't code-signed, so Windows doesn't recognise it yet. Click **More info**, then **Run anyway**. To stop most of these warnings, right-click the zip before you extract it, choose **Properties**, tick **Unblock** and click OK.

### My antivirus quarantined a MaLa file {#antivirus}

Only download MaLa from [malafe.net](/download.html) or the MaLa releases page on GitHub. If the file came from there, restore it from quarantine and add the MaLa folder to your antivirus exclusions. If you are unsure, email first.

### Windows XP says "not a valid Win32 application" {#xp}

MaLa 2.0 needs Windows 10 or 11 (most of it also runs on Windows 7, which isn't supported). On Windows XP, use [MaLa 1.9](/download.html#v191).

## Playing {#playing}

### A game starts, then MaLa comes straight back {#game-quits}

Run the same game in the emulator on its own. If it doesn't run there, fix the emulator first. For an emulator other than MAME, set its window state to **Normal** on [[Options > Other Emu Config > Execution]] while testing, so you can read any error it shows. For MAME, the same setting is **Dos Window state** on [[Options > MAME Config > Basics]].

### No pictures or videos {#no-pictures}

- Check **Show pictures** and **Show videos** are ticked: [[Options > GUI > Options > Pictures and Video]]. When they are off, Options says so beside the picture and video folders.
- Check the folders on [[Options > MAME Config > Pictures and Videos]] (or the emulator's own on [[Options > Other Emu Config > Options]]).
- Files are named after the game's ROM name: `pacman.png`, `pacman.mp4`. Videos can be `.avi`, `.mp4` or animated `.gif`.
- If the layout's own pictures (background, logo) are missing, check the layout folder on [[Options > GUI > Layout]]. MaLa looks for layout pictures in that folder, whatever folder the layout file names.

### The layout's background or logo is missing {#layout-pictures}

The layout's pictures are not where MaLa looks for them. See [Where the pictures go](/help/2.0/how-to/layouts/#pictures).

### The joystick doesn't do anything {#joystick}

Tick **Use joystick** on [[Options > Controller > Joystick]], then use the **Check** tab there to see which buttons Windows reports as you press them. See [Controller](/help/2.0/options/controller/#joystick).

### MaLa takes a long time to appear when Windows starts {#slow-start}

Windows holds back every startup program until the PC has gone quiet. MaLa appears by itself; give it a minute. **Start MaLa sooner** on [[Options > GUI > MaLa Start]] shortens the wait. See [GUI](/help/2.0/options/gui/#start).

### MaLa starts twice, or the second start does nothing {#starts-twice}

Your cabinet may start MaLa two ways: **Start with windows** in Options, and your own shortcut or scheduled task. Only one MaLa runs, so this does no harm, but switch one of them off.

## Upgrading from 1.x {#upgrade}

### After upgrading, MaLa shows a window about another MaLa install {#old-paths}

Your settings were copied from your old MaLa folder and some of them still point into it. Use [[Options > Backup / Paths > Paths]] **Use this install's folders**: it makes a backup, points those settings at the same folders in your new install where they exist there, and restarts MaLa. See [Backup / Paths](/help/2.0/options/backup-and-paths/#paths).

### A plugin still uses my old folder {#plugin-settings}

Plugins keep their own settings files, which MaLa can't check. Open each plugin's settings from [[Options > Event Plugins]] (**Configure**) and save them again from the new folder.

### Can I go back to MaLa 1.x? {#go-back}

Yes, if you installed 2.0 in a copy: your original folder is untouched, so just run 1.x from there. MaLa 1.x can't read some of the files MaLa 2.0 writes, so don't point 1.x at a 2.0 folder. MaLa 2.0 also saved your 1.x files in the `v1_backup` folder of the copy.

## Questions {#questions}

### How do I get back to Options? {#options}

Right-click anywhere in MaLa and choose **Options**. If you've set a key for it on [[Controller > Keyboard > Options]], press that instead.

### Does MaLa work with my keyboard encoder (I-PAC and others)? {#encoders}

Yes. An encoder sends keys, so set the keys on [[Controller > Keyboard]]. If your encoder can be programmed from a command line, MaLa can also load a key layout per emulator or game: see [Controller](/help/2.0/options/controller/#encoder).

### Does MaLa support the LEDWiz? {#ledwiz}

Yes, through a plugin. See the [Plugins page](/plugins.html) and [Event Plugins](/help/2.0/options/plugins/).

### Can I change the names of games? {#names}

Yes, with the [Game List Editor](/help/2.0/game-list-editor/).

### How do I add another emulator? {#add-emulator}

See [Add another emulator](/help/2.0/how-to/add-an-emulator/): test it at a command prompt, add it on [[Options > Other Emu Config]], then refresh its game list.

### How do I get all my games for another emulator into a list? {#other-emulator-games}

Switch to the emulator and choose **Refresh main game list** from the MaLa menu. MaLa lists every file in the emulator's Rom path with one of its extensions in its **All Games** list. For smaller lists, use the [Game List Editor](/help/2.0/game-list-editor/).

### Can games from several emulators be in one list? {#several-emulators}

Not in one game list: each list belongs to one emulator. To reach all your emulators from one place, use [the MaLa Tree](/help/2.0/tree/): one menu, with a node for each emulator's lists. Mixing emulators in one list is planned for a later version.

### Can I use two versions of MAME? {#two-mames}

Yes, as two emulators. Keep MAME on [[Options > MAME Config]], and add the other version, in its own folder, on [[Options > Other Emu Config]] like any other emulator: extension `zip`, command line `-rompath "%path%" %rom%`. Its games are listed by file name. Choosing a MAME version automatically for each game is planned for a later version.

### Where do I get layouts? {#layouts}

From the [Layouts page](/layouts.html). How to install one: [Get and install layouts](/help/2.0/how-to/layouts/).

### Can each emulator or game list have its own layout? {#layout-per-list}

Yes: see [Layout names for Auto layout switch](/help/2.0/options/gui/#layout-switch).

### Can I move MaLa to another folder or PC? {#move}

Yes. Everything MaLa keeps is in its own folder. Make the paths relative first ([[Backup / Paths > Paths]]), so the copy doesn't keep using the old folder. See [Backup / Paths](/help/2.0/options/backup-and-paths/#paths).

### Which picture, video and music formats work? {#formats}

See the [reference page](/help/2.0/reference/#formats).

## Sending a log {#log}

MaLa writes `MaLa.log` in its own folder. When something goes wrong:

1. Make the problem happen again.
2. Email `MaLa.log` to [malatesters@malafe.net](mailto:malatesters@malafe.net), with a line on what you did and what you expected. Logs roll over when they get big, so send `MaLa.1.log` to `MaLa.4.log` too if they are there.
3. Say which Windows version you have, and which emulator or tool you were using.

If the problem happened the **first** time MaLa 2.0 started on your settings, send the log from that run before starting MaLa again. See [Credits, Help and Logging](/help/2.0/options/logging/) for the logging level.
