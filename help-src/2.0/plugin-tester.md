title: MaLa Plugin Tester
menu: Plugin Tester
order: 56

The MaLa Plugin Tester (`MaLaPluginTester.exe`, in the MaLa folder) is for plugin authors. It loads MaLa plugins (`.mplugin` files) and sends them the same events MaLa would, such as game started or game list changed. It does this **without MaLa running**, and logs what the plugin did.

![The Plugin Tester: plugins and events on the left, the game details in the middle, the log below](plugin-tester.png)

## Getting started {#start}

1. Add a plugin, or put it in the `plugins` folder beside the program. Plugins in that folder load by themselves.
2. Fill in the game, emulator and list details, or **Load** a saved set. At start, the tester loads `SamplePlugInData.ini` from its own folder if that file is there.
3. Fire events, and read in the log what the plugin did.

## Good to know {#notes}

- The plugin SDK (the `MaLaPluginSDK` folder in the MaLa download) explains every event, with example plugins in Delphi, C++, C# and Rust. See also [[Options > Plugins]] on [Plugins](/help/2.0/options/plugins/).
- While testing, you can enable, disable, reload or remove each plugin. A plugin's **Configure** button opens its own settings window, the same as in MaLa's Options.
- Some plugin settings windows are set up in a way that would leave MaLa stuck behind them. When the tester sees this, it writes **DIALOG OWNER PROBLEM** in the log. The SDK explains the fix.
- The tester keeps its own log, `MaLaPluginTester.log`, beside the program. It is overwritten each time the tester starts.
