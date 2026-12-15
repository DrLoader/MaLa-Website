title: Event Plugins
order: 100

The **Event Plugins** tab lists the plugins in MaLa's `plugins` folder. A plugin is a `.mplugin` file that reacts to what MaLa does -- a game starting, a game selected, the screensaver -- to drive LED boards, displays, sounds or anything else.

![The Event Plugins tab](plugins.png)

## Using plugins {#using}

1. Put the `.mplugin` file in the `plugins` folder in MaLa's folder.
2. Restart MaLa. The plugin appears in the list.
3. **Untick** a plugin to turn it off. The change applies after MaLa restarts.
4. Select a plugin to see the events it uses, and click **Configure** to change its settings (if it has any).

Plugins written for MaLa 1.x keep working in MaLa 2.0 without being rebuilt.

> IMPORTANT: Plugins keep their own settings files, which MaLa can't check. If you copied your MaLa folder from an older install, open each plugin with **Configure** and save its settings again from the new folder, or it may keep using the old one.

## Where to get plugins {#get}

See the [Plugins page](/plugins.html) on this site. Plugins come from their authors; MaLa doesn't include any.

## Writing a plugin {#write}

The `MaLaPluginSDK` folder in the MaLa download has the documentation (`README_SDK.html`) and example plugins in Delphi, C++, C# and Rust. [`MaLaPluginTester.exe`](/help/2.0/plugin-tester/) tests a plugin without MaLa.
