title: Hardware
order: 70

The **Hardware** tab is for LED and LCD boards that MaLa drives itself. Connect the board first, then click **Scan for Connected Hardware**.

> NOTE: Many LED boards (LEDWiz, for example) are driven by an event plugin instead. Those are set up on [Event Plugins](/help/2.0/options/plugins/), not here.

![The Hardware tab with no board connected](hardware.png)

## Controller {#controller}

MaLa uses up to two boards: **Primary Hardware** and **Secondary Hardware**. Pick a detected board under **Hardware to allocate** and click **Set** beside the slot; **Clear** frees the slot. Each slot shows the board it was given and how many LEDs it has. **Enable lcd** uses the primary board's LCD, with its **Rows** and **Cols**.

If a board you set up isn't found when MaLa starts (a different cabinet, or the board unplugged), MaLa tells you. Clear or reassign the slot here; you don't need the old board connected.

## LCD {#lcd}

What an LCD shows: **MaLa Start** (four rows of text at start-up), **Game list**, **Mame** and **Jukebox** screens. Each screen has a **Name**, the **Text** for each **Row**, its **Alignment** and **Display duration**, and can scroll long text. Screens show one after another; **New**, **Delete** and the arrows manage them. The **>** button inserts a field, such as the game's name or genre, into the text.

## LED {#led}

**Config:** light the **coin**, **button** and **player** LEDs for the selected game, turn the LEDs off while the emulator runs, and flash them when a game starts. **LED game files** is a folder of `romname.led` files saying which LEDs a game uses. **TEST - All On** / **All Off** check the wiring.

**Attract Mode:** light patterns that run when nobody is playing. Pick from the **Available attract modes** (made with [MalaAttractLED](/help/2.0/attract-led/)), set when they start and how long they run, and choose random selection.

**Event Sequences:** light patterns for MaLa events, such as starting a game.

LED settings for emulators other than MAME are on [[Other Emu Config > LCD and LED]].
